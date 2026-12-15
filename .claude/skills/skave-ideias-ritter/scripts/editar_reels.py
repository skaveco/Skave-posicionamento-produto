# Editor dos Reels (15 de Dezembro, 2026): corta os takes escolhidos do vídeo bruto, tira silêncios,
# monta a tela dividida (vídeo ou cartão em cima, Ritter embaixo), transcreve o áudio editado com o Whisper (medium),
# queima a legenda nas fontes da marca e os textos na tela, e exporta MP4 1080x1920.
# Uso: python3 editar_reels.py config.json  (exemplos de config em editar_reels_exemplos/).
# Requer ffmpeg, faster-whisper e as fontes Instrument Sans e Courier Prime numa pasta (ajuste fd abaixo).
# Os vídeos brutos ficam no Google Drive do Ritter; nada de vídeo é versionado no repositório.
import json,sys,subprocess,os,re
cfg=json.load(open(sys.argv[1]))
W='/tmp/claude-0/s/553761589809/scratchpad/ed/'+cfg['name']+'/'
os.makedirs(W,exist_ok=True)
FPS=30
def run(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: print(c);print(r.stderr[-3000:]);sys.exit(1)
sil=[tuple(map(float,l.split())) for l in open(cfg['sil'])]
words=[]
for s in json.load(open(cfg['words'])):
    for a,b,t in s['w']: words.append([a,b,t.strip()])
PAD=0.12; MAXGAP=cfg.get('maxgap',0.45)
# build kept intervals per take
pieces=[]  # (take_idx, a, b)
for ti,tk in enumerate(cfg['takes']):
    a,b=tk['r']
    cur=a
    for s0,s1 in sil:
        if s1<=a or s0>=b: continue
        g0=max(s0,a); g1=min(s1,b)
        if g1-g0>MAXGAP:
            if g0+PAD>cur+0.05: pieces.append([ti,cur,g0+PAD])
            cur=g1-PAD
    if b>cur+0.05: pieces.append([ti,cur,b])
    # trim leading if take start inside silence
# output timeline
t=0; tl=[]
for p in pieces:
    tl.append(p+[t]); t+=p[2]-p[1]
TOTAL=t
def mapt(x):
    for ti,a,b,o in tl:
        if a<=x<=b: return o+x-a
        if x<a: return o
    return TOTAL
def take_span(ti):
    ps=[p for p in tl if p[0]==ti]
    return ps[0][3], ps[-1][3]+ps[-1][2]-ps[-1][1]
# render pieces
lst=open(W+'list.txt','w')
for k,(ti,a,b,o) in enumerate(tl):
    tk=cfg['takes'][ti]
    d=b-a
    sel=f"[0:v]fps={FPS},scale=1080:1920,setsar=1"
    if tk.get('top'):
        top=tk['top']; tst=top['t']+ (o-take_span(ti)[0])*top.get('follow',1)
        fy=cfg.get('face_y',0.18)
        bot=f"[0:v]fps={FPS},scale=1080:1920,setsar=1,crop=1080:960:0:{int(1920*fy)}[b]"
        tv=f"[1:v]fps={FPS},scale=-2:960,crop=1080:960,setsar=1[t]" if top.get('mode','cover')=='cover' else f"[1:v]fps={FPS},scale=1080:-2,pad=1080:960:0:(oh-ih)/2:color=0x252F25,setsar=1[t]"
        fc=f"{bot};{tv};[t][b]vstack[v]"
        inp=f"-ss {a:.3f} -t {d:.3f} -i '{cfg['src']}' -ss {tst:.3f} -t {d:.3f} -i '{top['src']}'"
        if top['src'].endswith('.png'): inp=f"-ss {a:.3f} -t {d:.3f} -i '{cfg['src']}' -loop 1 -framerate {FPS} -t {d:.3f} -i '{top['src']}'"
    else:
        z=tk.get('zoom',[1.0,1.12])[k%2] if tk.get('alt',True) else tk.get('zoom',[1.0])[0]
        fy=cfg.get('zoom_y',0.3)
        fc=f"{sel},scale={int(1080*z)//2*2}:{int(1920*z)//2*2},crop=1080:1920:(iw-1080)/2:(ih-1920)*{fy}[v]"
        inp=f"-ss {a:.3f} -t {d:.3f} -i '{cfg['src']}'"
    fo=min(0.03,d/4)
    if not os.path.exists(f'{W}p{k:03d}.mkv') or cfg.get('rerender'): run(f"ffmpeg -v error -y {inp} -filter_complex \"{fc};[0:a]afade=t=in:d={fo},afade=t=out:st={d-fo:.3f}:d={fo},aresample=48000[a]\" -map [v] -map [a] -t {d:.3f} -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {W}p{k:03d}.mkv")
    lst.write(f"file 'p{k:03d}.mkv'\n")
lst.close()
run(f"cd {W} && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy cat.mkv")
# captions: transcribe the edited audio
fix=cfg.get('fix',[])
run(f"cd {W} && ffmpeg -v error -y -i cat.mkv -vn -ac 1 -ar 16000 cat.wav")
if not os.path.exists(W+'cat.words.json') or cfg.get('retranscribe'):
    import numpy as np,wave
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
    w_=wave.open(W+'cat.wav');au=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(au,language='pt',word_timestamps=True,beam_size=5,initial_prompt=cfg.get('prompt'))
    json.dump([[x.start,x.end,x.word.strip()] for sg in segs for x in sg.words],open(W+'cat.words.json','w'),ensure_ascii=False)
toks=[list(x) for x in json.load(open(W+'cat.words.json'))]
for src,dst in fix:
    s_=src.split(' ');i=0;out=[]
    while i<len(toks):
        if [x[2].lower() for x in toks[i:i+len(s_)]]==[y.lower() for y in s_]:
            out.append([toks[i][0],toks[i+len(s_)-1][1],dst]); i+=len(s_)
        else: out.append(toks[i]); i+=1
    toks=[x for x in out if x[2]!='']
clauses=[];cur=[]
for tk in toks:
    cur.append(tk)
    if re.search(r'[.,?!:;]$',tk[2]): clauses.append(cur);cur=[]
if cur: clauses.append(cur)
MAXC=cfg.get('maxc',24)
chunks=[]
for cl in clauses:
    L=len(' '.join(x[2] for x in cl))
    n=max(1,-(-L//MAXC))
    target=L/n;cur=[];
    for tk in cl:
        cur.append(tk)
        if len(' '.join(x[2] for x in cur))>=target-3 and len(chunks)<10**6 and tk is not cl[-1]:
            chunks.append(cur);cur=[]
    if cur:
        if chunks and len(' '.join(x[2] for x in cur))<7 and len(' '.join(x[2] for x in chunks[-1]+cur))<=MAXC+8 and chunks[-1][-1] in cl: chunks[-1]+=cur
        else: chunks.append(cur)
def ts(x):
    x=max(0,x);h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"
def esc(s): return s.replace('{','(').replace('}',')')
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Instrument Sans SemiBold,78,&H00F6F8F8,&H00F6F8F8,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,5,0,2,90,90,{cfg.get('cap_mv',420)},1
Style: Hook,Instrument Sans,72,&H00252F25,&H00252F25,&H00F6F8F8,&H00000000,1,0,0,0,100,100,0,0,3,22,0,8,60,60,{cfg.get('hook_mv',1030)},1
Style: Cred,Courier Prime,30,&H00F6F8F8,&H00F6F8F8,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,2,0,3,36,36,980,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for i,c in enumerate(chunks):
    st=c[0][0]; en=chunks[i+1][0][0] if i+1<len(chunks) else c[-1][1]+0.3
    en=min(en,c[-1][1]+0.6)
    txt=' '.join(x[2] for x in c).strip()
    spl=any(take_span(i)[0]-0.01<=st<take_span(i)[1] for i,tk in enumerate(cfg['takes']) if tk.get('top'))
    pre='{\\an5\\pos(540,1000)}' if spl else ''
    ass+=f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{pre}{esc(txt)}\n"
for h in cfg.get('hooks',[]):
    st=take_span(h['from'])[0]; en=take_span(h['to'])[1]
    mv=f",0,0,{h['mv']}" if 'mv' in h else ",0,0,0"
    ass+=f"Dialogue: 1,{ts(st)},{ts(en)},Hook,{mv},,{{\\fad(150,150)}}{esc(h['text'])}\n"
for c in cfg.get('credits',[]):
    st=take_span(c['from'])[0]; en=take_span(c['to'])[1]
    ass+=f"Dialogue: 1,{ts(st)},{ts(en)},Cred,,0,0,0,,{esc(c['text'])}\n"
open(W+'subs.ass','w').write(ass)
fd='/tmp/claude-0/s/553761589809/scratchpad/fonts'
run(f"cd {W} && ffmpeg -v error -y -i cat.mkv -vf \"ass=subs.ass:fontsdir={fd}\" -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -r {FPS} -c:a aac -b:a 192k -movflags +faststart '{cfg['out']}'")
print('dur',round(TOTAL,2),'pieces',len(pieces))
print('\n'.join(f"{ts(c[0][0])} {' '.join(x[2] for x in c)}" for c in chunks))
