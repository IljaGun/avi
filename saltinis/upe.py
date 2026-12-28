"""AVI teksto upe. Raides lankstomos pagal logotipo linija (vidurio linija ir 8u storis is logo v2).
pip install uharfbuzz fonttools brotli markdown; python3 saltinis/upe.py -> ../index.html"""
import datetime, hashlib, io, json, pathlib, random
import markdown
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
H=pathlib.Path(__file__).resolve().parent; 
f=instantiateVariableFont(TTFont(H.parent/"HankenGrotesk.woff2"),{"wght":800})
gs,cm,hm,UPM=f.getGlyphSet(),f.getBestCmap(),f["hmtx"],f["head"].unitsPerEm
CAP=f["OS/2"].sCapHeight; FILL=.9           # didziosios uzpildo 90 % eilutes
f.flavor=None; _b=io.BytesIO(); f.save(_b); HB=hb.Font(hb.Face(_b.getvalue()))
def adv(s):                        # raidziu zingsniai su kerningu (AV, TA, VA be skyliu)
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties()
    hb.shape(HB,b,{"kern":True,"liga":False}); assert len(b.glyph_infos)==len(s)
    return [p.x_advance/UPM+TR for p in b.glyph_positions]
PITCH=8/(2+FILL);   # trys eilutes nuo krasto iki krasto = lygiai 8u, logotipo storis
FS=PITCH*FILL*UPM/CAP; BIG=PITCH*(1+FILL)*UPM/CAP; TR=.004
def poly(ch,cache={}):
    if ch in cache: return cache[ch]
    pen=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); out=[];c=[]
    def add(fn,n):
        for i in range(1,n+1): c.append(fn(i/n))
    for op,a in pen.value:
        if op=="moveTo": c=[a[0]]
        elif op=="lineTo":
            p,q=c[-1],a[0]; n=max(1,int(max(abs(q[0]-p[0]),abs(q[1]-p[1]))/UPM*8))
            add(lambda t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t),n)
        elif op=="qCurveTo":
            pts=list(a); 
            for i in range(len(pts)-1):
                p=c[-1];k=pts[i];e=pts[i+1] if i==len(pts)-2 else ((k[0]+pts[i+1][0])/2,(k[1]+pts[i+1][1])/2)
                add(lambda t:tuple((1-t)**2*p[j]+2*t*(1-t)*k[j]+t*t*e[j] for j in(0,1)),4)
        elif op=="curveTo":
            p=c[-1];k,l,e=a
            add(lambda t:tuple((1-t)**3*p[j]+3*t*(1-t)**2*k[j]+3*t*t*(1-t)*l[j]+t**3*e[j] for j in(0,1)),6)
        elif op=="closePath": out.append(c)
    ys=[y for c in out for _,y in c]; lo,hi=min(ys),max(ys)
    if hi>CAP+30 or lo<-30:            # Š Ž Ė Į Q: su zenklu telpa i ta pati auksti, krastas lieka lygus
        lo=min(lo,0) if lo<-30 else 0; hi=hi if hi>CAP+30 else CAP
        out=[[(x,(y-lo)/(hi-lo)*CAP) for x,y in c] for c in out]
    cache[ch]=out; return out
width=lambda s,fs:sum(adv(s.upper()))*fs if s else 0
G=[]
def put(s,x,o,fs,fit=None):
    s=s.upper()
    k=(fit/width(s,fs)) if fit else 1
    for ch,a in zip(s,adv(s)):
        G.append([ch,round(x,3),round(o,3),round(fs/UPM,6),round(k,4)])
        x+=a*fs*k
    return x
A="automatizavimas artificial api agentai algoritmas architecture analytics atsekamumas auditas accuracy aversas avinas aišku automation atitiktis adresas".split()
V="vertė value vientisumas victory vienalinija valdymas vykdymas validation velocity vektorius version važtaraštis vežėjas visibility verified vieta".split()
I="intelligence integracija ilja inferencija innovation instrukcija indeksas importas įvykis įrankis įrodymas insight išmatuota interface infrastructure input".split()
T="llm rag mcp tokenas context užklausa model json sql webhook ocr sdk pdf csv xml edi erp crm wms tms cmr dataflow signal prompt".split()
L="konteineris krovinys route terminal uostas krantinė barža sandėlis muitinė svoris eta cargo suderinta patikrinta sujungta laiku atvyko pristatyta output result".split()
BIGS="aversas api automation value llm data".split()*2   # Iljos sarasas; du ratai, kad smulkus zodziai skirtusi
rnd=random.Random(7)
def stream():
    while 1:
        g=[rnd.sample(x,len(x)) for x in(A,V,I,T,L)]
        for i in range(max(map(len,g))):
            for x in g:
                if i<len(x): yield x[i]
src=stream(); x=0
for b in BIGS:
    x=put(b,x,-PITCH/2,BIG)
    seg=rnd.uniform(26,44)
    for o in(0,-PITCH):
        s=""
        while width(s,FS)<seg-4: s+=next(src)
        if o==0: seg=width(s,FS)
        else:
            while abs(width(s,FS)/seg-1)>.05:   # kad abi eilutes baigtusi kartu
                s="" 
                while width(s,FS)<seg*.95: s+=next(src)
        put(s,x,o,FS,seg)
    x+=seg
LEN=x; s=""
while width(s,FS)<LEN-2: s+=next(src)
put(s,0,PITCH,FS,LEN)
J=lambda v:json.dumps(v,separators=(",",":"),ensure_ascii=False)
F={ch:[[round(v) for px,py in c for v in(px,py-CAP/2)] for c in poly(ch)] for ch in sorted({g[0] for g in G})}
TXT=(H/"tekstas.md").read_text()          # ta pati teksta gauna puslapis ir llms.txt
U="https://askavi.lt/"; MAIL="ilja.gun@askavi.lt"; TEL="+37067988834"
ABOUT="askávi klausosi, kaip jūs dirbate, ir pagal tai kuria sistemą, skirtą tik jums. Ji sujungia jūsų duomenis, programas ir dirbtinį intelektą į vieną veikiantį darbą."
# Schema.org: tik tai, kas parasyta ir tekste. Imones dar nera, todel nera adreso, imones kodo ir darbo laiko
SCHEMA=J({"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":U+"#askavi","name":"askávi","alternateName":"askavi","url":U,"logo":U+"favicon.svg","description":ABOUT,"email":MAIL,"telephone":TEL,"address":{"@type":"PostalAddress","addressCountry":"LT"},"founder":{"@id":U+"#ilja-gun"},"contactPoint":{"@type":"ContactPoint","contactType":"customer service","email":MAIL,"telephone":TEL}},
 {"@type":"Person","@id":U+"#ilja-gun","name":"Ilja Gun","email":MAIL,"telephone":TEL,"sameAs":["https://www.linkedin.com/in/ilja-gun-linked/"],"worksFor":{"@id":U+"#askavi"}},
 {"@type":"WebSite","@id":U+"#svetaine","url":U,"name":"askávi","inLanguage":"lt","description":ABOUT,"publisher":{"@id":U+"#askavi"}}]})
html=(H/"index.tmpl.html").read_text().replace("/*TEKSTAS*/",markdown.markdown(TXT)).replace("/*SCHEMA*/",SCHEMA).replace("/*F*/",J(F)).replace("/*G*/",J(G)).replace("/*LEN*/",f"{LEN:.3f}")
(H.parent/"index.html").write_text(html); print(LEN,len(G),len(html))
(H.parent/"llms.txt").write_text(TXT)
R=H.parent; (R/"index.md").write_text(TXT)
(R/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{U}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>\n')
# Failai AI agentams: igudis (Agent Skills 0.2.0) ir istekliu katalogas (AI Catalog 0.9 / ARD)
K=R/".well-known"; N="askavi-pristatymas"; (K/"agent-skills"/N).mkdir(parents=True,exist_ok=True)
SK=(H/"skill.md").read_bytes(); (K/"agent-skills"/N/"SKILL.md").write_bytes(SK)
D=next(l for l in SK.decode().splitlines() if l.startswith("description: "))[13:]
P=lambda f,v:f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n")
P(K/"agent-skills"/"index.json",{"$schema":"https://schemas.agentskills.io/discovery/0.2.0/schema.json","skills":[{"name":N,"type":"skill-md","description":D,"url":f"/.well-known/agent-skills/{N}/SKILL.md","digest":"sha256:"+hashlib.sha256(SK).hexdigest()}]})
E=lambda i,n,t,u,d,q:{"identifier":"urn:air:askavi.lt:"+i,"displayName":n,"type":t,"url":U+u,"description":d,"representativeQueries":q}
P(K/"ai-catalog.json",{"specVersion":"0.9","host":{"displayName":"askávi","identifier":"https://askavi.lt"},"entries":[
 E(N+":skill","askávi pristatymas","application/agent-skills+md",f".well-known/agent-skills/{N}/SKILL.md",D,["Ar askávi tinka mano darbui?","Kaip parašyti askávi?"]),
 E("tekstas","askávi svetainės tekstas","text/markdown","index.md",ABOUT,["Kas yra askávi?","Kas atsako už askávi ir kaip saugomi duomenys?"])]})
