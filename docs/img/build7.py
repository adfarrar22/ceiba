from PIL import ImageFont
fr={}
def font(size,bold,mono):
    k=(size,bold,mono)
    if k not in fr:
        p='/System/Library/Fonts/Menlo.ttc' if mono else '/System/Library/Fonts/Helvetica.ttc'
        fr[k]=ImageFont.truetype(p,int(size*4),index=1 if bold else 0)
    return fr[k]
def tw(t,size,bold=False,mono=False): return font(size,bold,mono).getlength(t)/4
warn=[]
def esc(t): return t.replace('&','&amp;')

src=open('/tmp/overview-before.svg').read()
head=src[:src.index('<rect class="bg"')]
head=head.replace('--think-f:#fdeaf0;--think-s:#b02a4a;\n  }\n  @media','--think-f:#fdeaf0;--think-s:#b02a4a;\n    --wr-f:#fff4c2;   --wr-s:#9a6700;\n  }\n  @media')
head=head.replace('--think-f:#3a1020;--think-s:#f0637c;\n    }','--think-f:#3a1020;--think-s:#f0637c;\n      --wr-f:#3b2e00;   --wr-s:#d4a72c;\n    }')
head=head.replace('  .pk{fill:var(--key-s)}','''  .wr{fill:var(--wr-f);stroke:var(--wr-s);stroke-width:1.2}
  .rd{fill:none;stroke:var(--rule);stroke-width:1}
  .outer{fill:none;stroke:var(--line);stroke-width:1.4}
  .wt{font-size:10.6px;font-weight:700;fill:var(--ink)}
  .rt{font-size:10.6px;fill:var(--ink)}
  .nt{font-size:10.6px;fill:var(--muted)}
  .badge{font-size:8.6px;font-weight:700;letter-spacing:.7px;fill:var(--muted)}
  .wl{font-size:9.8px;font-weight:700;fill:var(--ink)}
  .chipt{font-size:8.6px;font-weight:700;text-anchor:middle;fill:#fff}
  .pn{fill:var(--line)}
  .pk{fill:var(--key-s)}''',1)
head=head.replace(head[head.index('<title id="t">'):head.index('</title>')+8],'<title id="t">Building the causal graph from the literature — overview</title>')
head=head.replace(head[head.index('<desc id="d">'):head.index('</desc>')+7],'<desc id="d">Roles: the human director, a main agent (orchestrator), one subagent (literature) and the scripts. Pipeline: a queue that re-checks current edges first; step 1 a literature subagent runs a corroboration search and extracts proposed edges; step 2 a script plans the test, counts storms per regime and writes the expected result first; step 3 a script runs nine fixed checks blind to papers and predictions; step 4 a script builds one card per edge with a recommendation; step 5 the human decides. Storm data (ERA5, GLORYS12, HURDAT2) starts 120 h before genesis. Verdicts are per storm stage and ENSO phase. Signed decisions are written to graph.yaml, read by the DAG-GP model.</desc>')

o=[];a=o.append
def T(cls,x,y,t,extra='',size=None,bold=False,mono=False,maxw=None):
    a('<text class="%s" x="%s" y="%s"%s>%s</text>'%(cls,x,y,extra,esc(t)))
    if maxw is not None and tw(t,size,bold,mono)>maxw: warn.append((t,round(tw(t,size,bold,mono)),maxw))
def sect(y,label):
    a('<line class="rule" x1="40" y1="%d" x2="1240" y2="%d"/>'%(y,y))
    a('<text class="h2" x="40" y="%d">%s</text>'%(y+18,label))
SC={'1':'pt','2':'pc','3':'pc','4':'pc','5':'pk'}
def chip(cx,cy,n):
    a('<circle class="%s" cx="%.1f" cy="%d" r="7"/><text class="chipt" x="%.1f" y="%d">%s</text>'%(SC[n],cx,cy,cx,cy+3,n))

a('<text class="h1" x="40" y="38">Building the causal graph from the literature — overview</text>')
# LEGEND (auto-spaced)
x=40;LY=56
items=[('key','files human director writes'),('think','agent (LLM)'),('code','script (no LLM)'),('doc','file agent writes to'),('data','outside the loop')]
for c,t in items:
    a('<rect class="%s" x="%d" y="%d" width="14" height="10" rx="2"/><text class="el" x="%d" y="%d">%s</text>'%(c,x,LY,x+20,LY+9,t))
    x+=20+tw(t,9.8)+26
a('<path class="loop" d="M%d,%d H%d" style="stroke-width:1.8"/><text class="el" x="%d" y="%d">literature agent writes here</text>'%(x,LY+5,x+32,x+40,LY+9))
x+=40+tw('literature agent writes here',9.8)+26
chip(x+7,LY+5,'2'); a('<text class="el" x="%d" y="%d">pipeline step that uses the file</text>'%(x+20,LY+9))

# ROLES
sect(78,'① ROLES')
RY=106;RH=58
roles=[(40,'key','You — Scientific Director','PERSON','set queue order · triage papers','write CONTEXT · PROTOCOL · decisions'),
(345,'think','Orchestrator','MAIN AGENT','the session you talk to · launches subagents','keeps STATUS · TRIED · LOG · queue'),
(650,'think','Literature agent','SUBAGENT','extracts proposed edges, delays, benchmarks','with page + quote · draws no conclusions'),
(955,'code','Scripts','NO LLM','steps 2 · 3 · 4 and graph.yaml','test script never sees papers')]
for x,c,n,b,d1,d2 in roles:
    a('<rect class="%s" x="%d" y="%d" width="285" height="%d" rx="7"/>'%(c,x,RY,RH))
    T('btm',x+14,RY+19,n,size=12,bold=True,maxw=285-28-75)
    a('<text class="badge" x="%d" y="%d" text-anchor="end">%s</text>'%(x+275,RY+18,b))
    T('bm',x+14,RY+36,d1,size=10.6,maxw=258); T('bm',x+14,RY+50,d2,size=10.6,maxw=258)

# STANDING FILES
sect(182,'② STANDING FILES')
FY=210;FH=74;FW=143
files=[('STATUS.md','doc','where we are · next','Orchestrator writes','all'),
('INBOX.md','doc','proposed nodes · append','Literature agent adds',['1']),
('benchmarks.yaml','doc','datasets + equations','Lit. agent adds · you OK',['1','2','3']),
('TRIED.md','doc','claims tested · append','Orchestrator appends',['2','3']),
('LOG.md','doc','every run · append-only','Orchestrator appends','all'),
('CONTEXT.md','key','goal · nodes · regimes','You write',['1','2','3']),
('PROTOCOL.md','key','rules · verdict table','You write','all'),
('decisions/','key','your verdict + why','You write',['5'])]
FX=[40+151*i for i in range(8)]
for i,(n,c,d,wr,st) in enumerate(files):
    x=FX[i]
    a('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="6"/>'%(c,x,FY,FW,FH))
    T('btm mono',x+10,FY+18,n,size=12,bold=True,mono=True,maxw=FW-16)
    T('bm',x+10,FY+34,d,size=10.6,maxw=FW-16)
    T('wl',x+10,FY+48,wr,size=9.8,bold=True,maxw=FW-16)
    if st=='all':
        T('badge',x+10,FY+65,'ALL STEPS',size=8.6,bold=True,maxw=FW-16)
    else:
        for k,s in enumerate(st): chip(x+17+17*k,FY+61,s)
FB=FY+FH

# PIPELINE
sect(304,'③ PIPELINE')
TP=344;PH=172;PW=170;GAP=36
PX=[40+(PW+GAP)*i for i in range(6)]
def io(x,y0,ins,outs):
    y=y0
    for d in ins: T('io',x+12,y,d,size=10,mono=True,maxw=PW-18); y+=12.5
    y+=3
    for d in outs: T('io',x+12,y,d,size=10,mono=True,maxw=PW-18); y+=12.5
# queue
x=PX[0]
a('<rect class="doc" x="%d" y="%d" width="%d" height="%d" rx="8"/>'%(x,TP,PW,PH))
T('bt',x+12,TP+24,'Queue',size=13.5,bold=True,maxw=PW-20)
T('badge',x+12,TP+38,'FILE · queue.yaml',size=8.6,bold=True,maxw=PW-20)
T('bd',x+12,TP+57,'current edges first, then',size=10.6,maxw=PW-20)
T('bd',x+12,TP+70,'proposed edges · conflicts',size=10.6,maxw=PW-20)
a('<line class="rule" x1="%d" y1="%d" x2="%d" y2="%d"/>'%(x+10,TP+82,x+PW-10,TP+82))
T('wl',x+12,TP+97,'Orchestrator adds',size=9.8,bold=True,maxw=PW-20)
T('wl',x+12,TP+110,'you set the order',size=9.8,bold=True,maxw=PW-20)
T('it',x+12,TP+128,'≤ 3 in testing at once',size=9.8,maxw=PW-20)
steps=[(1,'think','1','Extract','LITERATURE SUBAGENT','corroboration search, then','proposed edges from papers',['in : queue item','     paper'],['out: claims.yaml','     INBOX.md','     benchmarks.yaml']),
(2,'code','2','Plan the test','SCRIPT','counts storms per regime','writes expected result first',['in : claims.yaml','     TRIED.md','     benchmarks.yaml'],['out: test_request.yaml']),
(4,'code','4','Card','SCRIPT','pass / fail per check','+ one-line recommendation',['in : claims.yaml','     result.json'],['out: card.md']),
(5,'key','5','You decide','YOU','confirm or override verdict','1–3 min · override = reason',['in : card.md'],['out: decisions/E-xx.md'])]
for i,c,n,t,b,d1,d2,ins,outs in steps:
    x=PX[i]
    a('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="8"/>'%(c,x,TP,PW,PH))
    a('<circle class="%s" cx="%d" cy="%d" r="9"/><text class="num" x="%d" y="%d">%s</text>'%(SC[n],x+18,TP+19,x+18,TP+23,n))
    T('bt',x+34,TP+24,t,size=13.5,bold=True,maxw=PW-40)
    T('badge',x+12,TP+38,b,size=8.6,bold=True,maxw=PW-20)
    T('bd',x+12,TP+57,d1,size=10.6,maxw=PW-20); T('bd',x+12,TP+70,d2,size=10.6,maxw=PW-20)
    a('<line class="rule" x1="%d" y1="%d" x2="%d" y2="%d"/>'%(x+10,TP+82,x+PW-10,TP+82))
    io(x,TP+97,ins,outs)
# step 3, plain script
x=PX[3]
a('<rect class="code" x="%d" y="%d" width="%d" height="%d" rx="8"/>'%(x,TP,PW,PH))
a('<circle class="pc" cx="%d" cy="%d" r="9"/><text class="num" x="%d" y="%d">3</text>'%(x+18,TP+19,x+18,TP+23))
T('bt',x+34,TP+24,'Test bench',size=13.5,bold=True,maxw=PW-40)
T('badge',x+12,TP+38,'SCRIPT',size=8.6,bold=True,maxw=PW-20)
T('bd',x+12,TP+57,'9 fixed checks per regime',size=10.6,maxw=PW-20)
T('bd',x+12,TP+70,'blind: no papers, no prediction',size=10.6,maxw=PW-20)
a('<line class="rule" x1="%d" y1="%d" x2="%d" y2="%d"/>'%(x+10,TP+82,x+PW-10,TP+82))
io(x,TP+97,['in : test_request.yaml','     storm_table'],['out: result.json'])

B=TP+PH
for i in range(5):
    a('<path class="edge" d="M%d,%d H%d"/>'%(PX[i]+PW,TP+60,PX[i+1]-2))
# literature agent writes up to files
x1=PX[1]
a('<path class="loop" d="M%d,%d V%d"/>'%(290,TP,FB+2))
a('<text class="el" x="282" y="%d" text-anchor="end">proposed nodes</text>'%(TP-10))
a('<path class="loop" d="M%d,%d V%d"/>'%(380,TP,FB+2))
a('<text class="el" x="388" y="%d">candidate benchmarks</text>'%(TP-10))
# step 5 -> decisions/
a('<path class="edge" d="M%d,%d V%d"/>'%(1168,TP,FB+2))
a('<text class="el" x="1160" y="%d" text-anchor="end">your decision</text>'%(TP-10))
# papers + new-claims loop
PY=B+30
x=PX[1]
a('<rect class="data" x="%d" y="%d" width="%d" height="44" rx="7"/>'%(x,PY,PW))
T('btm',x+12,PY+18,'Papers',size=12,bold=True,maxw=PW-20)
T('bm',x+12,PY+33,'pinned journals · alerts · yours',size=10.6,maxw=PW-20)
a('<path class="edge" d="M%d,%d V%d"/>'%(x+PW//2,PY,B+2))
a('<path class="loop" d="M%d,%d V%d H%d V%d"/>'%(PX[1]+20,B,B+26,PX[0]+PW//2,B+4))
T('el',PX[0]+PW//2+8,B+42,'new claims',size=9.8,maxw=90)
x=PX[3]
a('<rect class="data" x="%d" y="%d" width="%d" height="58" rx="7"/>'%(x,PY,PW))
T('btm',x+12,PY+18,'Storm data',size=12,bold=True,maxw=PW-20)
T('bm',x+12,PY+33,'ERA5 · GLORYS12 · HURDAT2',size=10.6,maxw=PW-20)
T('bm',x+12,PY+47,'incl. intensity · from −120 h',size=10.6,maxw=PW-20)
a('<path class="edge" d="M%d,%d V%d"/>'%(x+PW//2,PY,B+2))

# OUTPUT
O=PY+58+26
sect(O,'④ OUTPUT')
Y=O+32;OH=58
a('<rect class="rd" x="40" y="%d" width="660" height="%d" rx="8"/>'%(Y,OH))
T('bt',56,Y+22,'Regimes',size=13.5,bold=True)
T('bd',56,Y+38,'Verdict per regime: formation · early development · rapid intensification · neither, × ENSO phase.',size=10.6,maxw=630)
T('bd',56,Y+51,'graph.yaml tags each edge with its regimes — pick a regime to get that regime\'s graph.',size=10.6,maxw=630)
GX=PX[5]
a('<rect class="data" x="740" y="%d" width="270" height="%d" rx="8"/>'%(Y,OH))
T('bt',756,Y+22,'DAG-GP model',size=13.5,bold=True)
T('bd',756,Y+38,'reads graph.yaml · never edits it',size=10.6,maxw=240); T('bd',756,Y+51,'training and inference live here',size=10.6,maxw=240)
a('<rect class="code" x="%d" y="%d" width="%d" height="%d" rx="8"/>'%(GX,Y,PW,OH))
T('bt mono',GX+14,Y+22,'graph.yaml',size=13.5,bold=True,mono=True)
T('bd',GX+14,Y+38,'nodes · edges · lags · extent',size=10.6,maxw=PW-20); T('bd',GX+14,Y+51,'signed decisions only',size=10.6,maxw=PW-20)
a('<path class="edge" d="M%d,%d V%d"/>'%(GX+PW//2,B,Y-2))
T('el',GX+PW//2-8,B+56,'writes to script once decided',extra=' text-anchor="end"',size=9.8)
a('<path class="edge" d="M%d,%d H%d"/>'%(GX,Y+OH//2,1012))
NY=Y+OH+22
T('it',40,NY,'Agents never supply an edge, lag, footprint, threshold, or causal conclusion. They may propose a new node, with a source, to INBOX.md — never remove one.',size=9.8,maxw=1200)

# ACCESS
R=NY+18
sect(R,'⑤ ACCESS')
a('<rect class="wr" x="880" y="%d" width="14" height="10" rx="2"/><text class="el" x="900" y="%d">can change it</text>'%(R+9,R+18))
a('<rect class="rd" x="1000" y="%d" width="14" height="10" rx="2"/><text class="el" x="1020" y="%d">reads only</text>'%(R+9,R+18))
a('<text class="el" x="1100" y="%d">— no access</text>'%(R+18))
x0=236;cw=125;y0=R+28
for i,f in enumerate([f[0] for f in files]):
    T('btm mono',x0+i*cw+cw/2-2,y0+12,f,extra=' text-anchor="middle" style="font-size:10.5px"',size=10.5,bold=True,mono=True,maxw=cw-4)
rows=[('You','key','person',[('r','reads'),('w','moves accepted'),('w','approves'),('r','reads'),('r','reads'),('w','writes'),('w','writes'),('w','writes')]),
('Orchestrator','think','main agent',[('w','writes'),('r','reads'),('r','reads'),('w','appends'),('w','appends'),('r','reads'),('r','reads'),('r','reads')]),
('Literature agent','think','subagent',[('n','—'),('w','appends'),('w','adds candidates'),('n','—'),('n','—'),('r','reads'),('r','reads'),('n','—')]),
('Test script','code','script',[('n','—'),('n','—'),('r','"in use" only'),('n','—'),('n','—'),('r','reads regimes'),('r','reads'),('n','—')])]
for r,(nm,c,kind,cells) in enumerate(rows):
    y=y0+22+r*26
    a('<rect class="%s" x="40" y="%d" width="14" height="10" rx="2"/><text class="btm" x="62" y="%d">%s</text><text class="bm" x="168" y="%d">%s</text>'%(c,y+8,y+17,nm,y+17,kind))
    for i,(k,t) in enumerate(cells):
        x=x0+i*cw
        a('<rect class="%s" x="%.1f" y="%d" width="%d" height="24" rx="4"/>'%('wr' if k=='w' else 'rd',x,y+1,cw-4))
        T({'w':'wt','r':'rt','n':'nt'}[k],'%.1f'%(x+cw/2-2),y+17,t,extra=' text-anchor="middle"',size=10.6,bold=(k=='w'),maxw=cw-12)
yb=y0+22+4*26
T('it',40,yb+14,'Only you write CONTEXT.md, PROTOCOL.md and decisions/. The test script never reads TRIED.md, STATUS.md, decisions/, predictions/ or the papers.',size=9.8,maxw=1200)
T('it',40,yb+28,'Proposed access, not yet confirmed — once you agree, it goes into PROTOCOL.md as the agents\' rules.',size=9.8,maxw=1200)

# QUICK REFERENCE
Q=yb+44
sect(Q,'⑥ QUICK REFERENCE')
RHq=17;ty=Q+40
for cx,t in [(62,'FILE'),(190,'WRITTEN BY')]: a('<text class="badge" x="%d" y="%d">%s</text>'%(cx,ty,t))
a('<line class="rule" x1="40" y1="%d" x2="610" y2="%d"/>'%(ty+5,ty+5))
frows=[('STATUS.md','doc','Orchestrator'),('queue.yaml','doc','Orchestrator adds items · you set the order'),('INBOX.md','doc','Literature agent (appends)'),
('benchmarks.yaml','doc','Literature agent adds candidates · you approve'),('TRIED.md','doc','Orchestrator (appends)'),('LOG.md','doc','Orchestrator (appends)'),
('CONTEXT.md','key','You'),('PROTOCOL.md','key','You'),('decisions/','key','You · INDEX.md rebuilt by script')]
for k,(fn,c,wr) in enumerate(frows):
    y=ty+18+RHq*k
    a('<rect class="%s" x="40" y="%d" width="12" height="9" rx="2"/>'%(c,y-8))
    T('btm mono',62,y,fn,extra=' style="font-size:10.5px"',size=10.5,bold=True,mono=True,maxw=120)
    T('bd',190,y,wr,size=10.6,maxw=400)
for cx,t in [(650,'STEP'),(772,'DONE BY'),(940,'WRITES')]: a('<text class="badge" x="%d" y="%d">%s</text>'%(cx,ty,t))
a('<line class="rule" x1="650" y1="%d" x2="1240" y2="%d"/>'%(ty+5,ty+5))
srows=[('1  Extract','Literature subagent','claims.yaml · INBOX.md · benchmarks.yaml'),('2  Plan the test','Script (no LLM)','test_request.yaml'),
('3  Test bench','Script (no LLM)','result.json'),('4  Card','Script (no LLM)','card.md'),('5  You decide','You','decisions/E-xx.md')]
for k,(st,who,wr) in enumerate(srows):
    y=ty+18+RHq*k
    T('btm',650,y,st,size=10.6,bold=True,maxw=115); T('bd',772,y,who,size=10.6,maxw=160); T('io',940,y,wr,size=10,mono=True,maxw=300)
T('it',650,ty+18+RHq*5+8,'The orchestrator (main agent) is not a step — it launches the subagents and keeps the files above.',size=9.8,maxw=590)
HT=ty+18+RHq*9+22
out=head+'<rect class="bg" width="1280" height="%d"/>\n'%HT+'\n'.join(o)+'\n</svg>\n'
out=out.replace('viewBox="0 0 1280 760" width="1280" height="760"','viewBox="0 0 1280 %d" width="1280" height="%d"'%(HT,HT))
open('/tmp/gen/new7.svg','w').write(out)
print('height',HT)
for w in warn: print('WIDE',w)
