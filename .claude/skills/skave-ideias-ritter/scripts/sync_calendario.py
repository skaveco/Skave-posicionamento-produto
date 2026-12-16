"""Gera os registros do Calendário de conteúdos a partir dos conteudo.md.

Uso:
    python3 -I sync_calendario.py "<pasta Conteúdos de posts>" "<pasta de saída>"

Antes, marca como publicado todo post cuja data já passou (no fuso de São Paulo),
atualizando o conteudo.md, o _semana.md e o _calendario.md. Depois lê todos os
conteudo.md abaixo da pasta de posts e grava, na pasta de saída,
um JSON por publicação (<doc_id>.json) e um manifest.json com a lista de
doc_ids e caminhos. Os JSONs são enviados ao banco do calendário com a ação
"batch" do ArtifactData (coleção "posts"), um "set" por arquivo.
"""
import datetime as dt
import json
import pathlib
import re
import sys
import unicodedata

MESES = {m: i for i, m in enumerate(
    ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
     "agosto", "setembro", "outubro", "novembro", "dezembro"], 1)}
CAMPOS = ["titulo", "data", "horario", "horario_motivo", "rede", "formato", "tipo_reels", "funil", "pilar", "dor", "status",
          "producao", "template", "modo_cor", "link_arte", "ordem"]


def nfc(s):
    return unicodedata.normalize("NFC", s)


def slug(s, n=48):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(s) > n:
        s = s[:n + 1].rsplit("-", maxsplit=1)[0]
    return s or "post"


def data_iso(texto):
    m = re.match(r"\s*(\d{1,2}) de ([A-Za-zçÇ]+),? (\d{4})", nfc(texto or ""))
    if not m:
        raise ValueError(f"data fora do padrão '16 de Novembro, 2026': {texto!r}")
    mes = MESES.get(m.group(2).lower())
    if not mes:
        raise ValueError(f"mês desconhecido: {m.group(2)!r}")
    return f"{int(m.group(3)):04d}-{mes:02d}-{int(m.group(1)):02d}"


def _limpo(t):
    t = re.sub(r"\*\*|\*|`", "", t)
    return re.sub(r"\s+", " ", t).strip()


def gravacao(corpo, meta):
    """Sugestão de gravação e formato, mostrada no calendário no lugar da dor."""
    notas = re.search(r"^## Notas de produção\s*\n(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    notas = notas.group(1) if notas else ""
    fundo = re.search(r"^## Vídeo de fundo\s*\n(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    fundo = _limpo(fundo.group(1)) if fundo else ""
    formato = nfc(meta.get("formato", ""))
    tipo = nfc(meta.get("tipo_reels", ""))
    partes, curto = [], ""
    m = re.search(r"\*\*Formato viral:?\s*(.*?)\*\*:?\s*(.*?)(?=CTA principal|\n\n|\Z)", notas, re.S)
    if m:
        viral = _limpo((m.group(1) + " " + m.group(2)).strip(" .:"))
        viral = viral[0].upper() + viral[1:] if viral else ""
        if viral:
            partes.append(viral.rstrip(".") + ".")
            curto = re.split(r"[,(]| com | e ", viral, maxsplit=1)[0].strip()
    elif notas.strip():
        primeiro = _limpo(re.split(r"\n\s*\n", notas.strip(), maxsplit=1)[0])
        primeiro = re.split(r"CTA principal", primeiro, maxsplit=1)[0].strip()
        if primeiro:
            partes.append(primeiro.rstrip(".") + ".")
            curto = re.sub(r"^Formato:\s*", "", re.split(r"[.,(]", primeiro, maxsplit=1)[0]).strip()
    if fundo:
        partes.append("Vídeo de fundo: " + fundo)
    if formato == "Reels" and tipo:
        curto = f"{tipo} · {curto}" if curto and curto.lower() != tipo.lower() else tipo
    if len(curto) > 60:
        curto = curto[:57].rsplit(" ", maxsplit=1)[0] + "…"
    return " ".join(partes), curto


def ler(md, raiz):
    s = nfc(md.read_text(encoding="utf-8"))
    fm = re.match(r"---\n(.*?)\n---\n?(.*)", s, re.S)
    if not fm:
        raise ValueError(f"{md}: sem frontmatter")
    meta = {}
    for linha in fm.group(1).splitlines():
        if ":" in linha:
            k, v = linha.split(":", 1)
            meta[k.strip()] = v.strip()
    corpo = fm.group(2)
    texto = re.search(r"^## Texto publicável\s*\n(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    doc = {k: meta.get(k, "") for k in CAMPOS}
    doc["data"] = data_iso(meta.get("data", ""))
    doc["status"] = (doc["status"] or "rascunho").lower()
    doc["texto"] = texto.group(1).strip() if texto else ""
    legenda = re.search(r"^## Legenda\s*\n(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    doc["legenda"] = legenda.group(1).strip() if legenda else ""
    tela = re.search(r"^## Texto na tela\s*\n(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    doc["texto_tela"] = "\n".join(l.strip() for l in tela.group(1).splitlines() if l.strip().startswith("- ")) if tela else ""
    doc["gravacao"], doc["formato_curto"] = gravacao(corpo, meta)
    pasta = md.parent
    arte = pasta / "arte"
    doc["artes"] = len(list(arte.glob("*.png"))) + len(list(arte.glob("*.pdf"))) if arte.is_dir() else 0
    doc["pasta"] = nfc(str(pasta.relative_to(raiz.parent)))
    mtime = max([md.stat().st_mtime] + [p.stat().st_mtime for p in arte.glob("*.png")] if arte.is_dir() else [md.stat().st_mtime])
    doc["atualizado_em"] = dt.datetime.fromtimestamp(mtime, dt.timezone.utc).isoformat(timespec="seconds")
    doc_id = f"{doc['data']}-{slug(doc['formato'], 12)}-{slug(doc['titulo'])}"
    if nfc(doc["rede"]).lower() == "linkedin":
        doc_id = f"{doc['data']}-linkedin-{slug(doc['formato'], 12)}-{slug(doc['titulo'], 40)}"
    return doc_id, doc


STATUS = ["rascunho", "aprovado", "em produção", "arte pronta", "publicado"]


def hoje_brasil():
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    except Exception:
        return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=3)).date()


def semana_de(pasta):
    """Pasta da semana de um post. Posts do LinkedIn ficam em <semana>/LinkedIn/<post>."""
    return pasta.parent.parent if pasta.parent.name == "LinkedIn" else pasta.parent


def marcar_publicados(raiz, hoje):
    """Regra de Ritter (16 de Novembro, 2026): post cuja data já passou conta como publicado.

    Atualiza o status no conteudo.md, a linha correspondente no _semana.md e os totais do
    _calendario.md do mês. Devolve a lista de pastas alteradas."""
    alterados = []
    for md in sorted(raiz.rglob("conteudo.md")):
        s = md.read_text(encoding="utf-8")
        m_data = re.search(r"^data:\s*(.*)$", s, re.M)
        m_st = re.search(r"^status:\s*(.*)$", s, re.M)
        if not m_data or not m_st or m_st.group(1).strip() == "publicado":
            continue
        try:
            d = dt.date.fromisoformat(data_iso(m_data.group(1)))
        except ValueError:
            continue
        if d >= hoje:
            continue
        md.write_text(s[:m_st.start()] + "status: publicado" + s[m_st.end():], encoding="utf-8")
        pasta = md.parent
        semana = semana_de(pasta)
        sem = semana / "_semana.md"
        if sem.exists():
            linhas = sem.read_text(encoding="utf-8").split("\n")
            for i, l in enumerate(linhas):
                if nfc(pasta.name) in nfc(l) and l.rstrip().endswith("|"):
                    celulas = l.rstrip().rstrip("|").split("|")
                    celulas[-1] = " publicado "
                    linhas[i] = "|".join(celulas) + "|"
            sem.write_text("\n".join(linhas), encoding="utf-8")
        alterados.append(pasta)
    for mes in sorted({semana_de(p).parent for p in alterados}):
        cal = mes / "_calendario.md"
        if not cal.exists():
            continue
        linhas = cal.read_text(encoding="utf-8").split("\n")
        for i, l in enumerate(linhas):
            m = re.match(r"^\| \[(.+?)\]\(<(.+?)/_semana\.md>\) \|", l)
            if not m:
                continue
            c = {k: 0 for k in STATUS}
            for md in (mes / m.group(2)).glob("*/conteudo.md"):
                st = re.search(r"^status:\s*(.*)$", md.read_text(encoding="utf-8"), re.M)
                if st and st.group(1).strip() in c:
                    c[st.group(1).strip()] += 1
            linhas[i] = f"| [{m.group(1)}](<{m.group(2)}/_semana.md>) | {sum(c.values())} | " + " | ".join(str(c[k]) for k in STATUS) + " |"
        cal.write_text("\n".join(linhas), encoding="utf-8")
    return alterados


def main():
    raiz = pathlib.Path(sys.argv[1]).resolve()
    out = pathlib.Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    manifest, erros = [], []
    publicados = marcar_publicados(raiz, hoje_brasil())
    for md in sorted(raiz.rglob("conteudo.md")):
        try:
            doc_id, doc = ler(md, raiz)
        except ValueError as e:
            erros.append(str(e))
            continue
        if any(m["doc_id"] == doc_id for m in manifest):
            erros.append(f"doc_id repetido: {doc_id} ({md})")
            continue
        f = out / f"{doc_id}.json"
        f.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        manifest.append({"doc_id": doc_id, "file_path": str(f), "status": doc["status"], "data": doc["data"]})
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"posts": len(manifest), "erros": erros, "marcados_publicados": [p.name for p in publicados],
                      "manifest": str(out / "manifest.json")}, ensure_ascii=False, indent=2))
    for m in manifest:
        print(m["doc_id"], m["status"], sep="\t")


if __name__ == "__main__":
    main()
