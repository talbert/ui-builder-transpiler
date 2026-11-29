import re,glob,os
tot=0;long=0;sent=0;missing=[];per=[]
for f in sorted(glob.glob('monograph/ch*.md')):
    s=open(f).read(); tot+=len(s.split())
    for m in re.finditer(r'!\[[^\]]*\]\(([^)]+)\)',s):
        p=os.path.normpath(os.path.join('monograph',m.group(1)))
        if not os.path.exists(p): missing.append((os.path.basename(f),m.group(1)))
    body=re.sub(r'```.*?```','',s,flags=re.S)
    l2=0;s2=0
    for l in body.split('\n'):
        if not l or l.startswith(('|','#','!','    ')): continue
        l=re.sub(r'`[^`]*`','X',l); l=re.sub(r'\[[A-Z]+[^\]]*\]','',l)
        for t in re.split(r'(?<=[.!?])\s+',l):
            n=len(t.split())
            if n>3: s2+=1; l2+=(n>25)
    sent+=s2; long+=l2; per.append((os.path.basename(f)[:6],l2))
print('words in chapters',tot,'| prose sentences',sent,'| over 25 words',long,'(%.1f%%)'%(100*long/sent))
print('missing figures',len(missing),missing[:8]); print(per)
