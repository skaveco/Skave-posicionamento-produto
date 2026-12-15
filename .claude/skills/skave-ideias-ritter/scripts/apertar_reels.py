# Segunda passada dos Reels (15 de Dezembro, 2026, pedido do Ritter: fala fluida, sem pausas).
# Uso: python3 apertar_reels.py <pasta de trabalho do editar_reels.py> <saida.mp4>
# Corta os intervalos entre palavras (transcrição Whisper) e qualquer trecho abaixo de -28 dB com 0,2 s ou mais,
# deixando cerca de 0,1 s de respiro. Confira o resultado transcrevendo de novo e comparando o texto.
import sys,json,os,subprocess,numpy as np,wave
n=sys.argv[1]; out=sys.argv[2]; W=f'./{n}/'
def run(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-2000:]);sys.exit(1)
run(f"ffmpeg -v error -y -i {W}cat.mkv -vn -ac 1 -ar 16000 {W}cat.wav")
w=wave.open(W+'cat.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;T=len(a)/16000
if not os.path.exists(W+'cat.words.json'):
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
    segs,_=m.transcribe(a,language='pt',word_timestamps=True,beam_size=5)
    json.dump([[x.start,x.end,x.word.strip()] for sg in segs for x in sg.words],open(W+'cat.words.json','w'),ensure_ascii=False)
ws=json.load(open(W+'cat.words.json'))
def rms(s,e):
    x=a[int(s*16000):int(e*16000)]; return 20*np.log10(np.sqrt((x**2).mean())+1e-9) if len(x) else -99
# energy-refined word edges: shrink word end while trailing 50ms frames are quiet
H=0.03
def trim_end(t,lo):
    while t-H>lo and rms(t-H,t)<-30: t-=H
    return t
def trim_start(t,hi):
    while t+H<hi and rms(t,t+H)<-30: t+=H
    return t
cuts=[]
GAPMIN=float(sys.argv[3]) if len(sys.argv)>3 else 0.22
KEEP=0.12
for i in range(len(ws)-1):
    e=ws[i][1]; s=ws[i+1][0]
    if s-e<GAPMIN or s-e>1.6: continue
    e2=trim_end(e,ws[i][0]+0.05); s2=trim_start(s,ws[i+1][1]-0.05)
    # also tighten: if gap still long
    c0=e2+KEEP/2; c1=s2-KEEP/2
    if c1-c0>0.12: cuts.append((c0,c1))
# energy pass: any quiet run (< -24 dB) of 0.16 s or more becomes 0.08 s
F=0.02;fr=[rms(i*F,(i+1)*F) for i in range(int(T/F))]
st=None
for i,v in enumerate(fr+[0]):
    if v<-28 and st is None: st=i
    if not v<-28 and st is not None:
        if (i-st)*F>=0.2: cuts.append((st*F+0.06,i*F-0.06))
        st=None
cuts.sort();mg=[]
for c in cuts:
    if mg and c[0]<=mg[-1][1]+0.05: mg[-1]=(mg[-1][0],max(mg[-1][1],c[1]))
    else: mg.append(c)
cuts=[c for c in mg if c[1]-c[0]>0.05]
keep=[];cur=0
for c0,c1 in cuts:
    keep.append((cur,c0));cur=c1
keep.append((cur,T))
print(n,'cuts',len(cuts),'removed',round(sum(c1-c0 for c0,c1 in cuts),2),'of',round(T,2))
lst=open(W+'t_list.txt','w')
for k,(s,e) in enumerate(keep):
    d=e-s; fo=min(0.015,d/4)
    run(f"ffmpeg -v error -y -ss {s:.3f} -t {d:.3f} -i {W}cat.mkv -af afade=t=in:d={fo},afade=t=out:st={d-fo:.3f}:d={fo} -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a pcm_s16le {W}t{k:03d}.mkv")
    lst.write(f"file 't{k:03d}.mkv'\n")
lst.close()
run(f"cd {W} && ffmpeg -v error -y -f concat -safe 0 -i t_list.txt -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart '{out}'")
json.dump(cuts,open(W+'cuts.json','w'))
