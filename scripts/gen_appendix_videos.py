# Builds monograph/appB-videos.md: every video found, with link and transcript status.
import os as _os
__ROOT__ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import os,glob,re
R=__ROOT__
T=R+'sources/youtube/transcripts/'
core={l.split('|')[0] for l in open(R+'sources/youtube/lists/core_devprogram.txt')}
batch={}
for f in sorted(glob.glob(R+'notes/batches/batch_*.list')):
    n=re.search(r'batch_(\d+)',f).group(1)
    for l in open(f): batch[os.path.basename(l.split('\t')[0])[:-4]]=n
rows=[l.rstrip('\n').split('|',4) for l in open(R+'sources/youtube/lists/relevant.txt')]
# Citations: count every [VID <id> ...] tag in the chapters. (notes/playlist/used-videos.json holds the same counts.)
cites={}
for f in glob.glob(R+'monograph/ch*.md'):
    for i in re.findall(r'\[VID ([\w-]{11})',open(f).read()): cites[i]=cites.get(i,0)+1
ncited=sum(1 for r in rows if r[0] in cites)
def title(i,t,ch):
    p=T+i+'.txt'
    if os.path.exists(p):
        h=open(p).read(600)
        m=re.search(r'^TITLE: (.*)$',h,re.M); c=re.search(r'^CHANNEL: (.*)$',h,re.M)
        if m and m.group(1): t=m.group(1)
        if c and c.group(1) and ch in('NA',''): ch=c.group(1)
    return t,ch
out=['# Appendix B. Video index\n','This appendix lists every video that the search found. The search ran on 2026-11-26.',
'The column "Notes" names the digest file in `notes/transcripts/` that covers the video. "No transcript" means YouTube offers no transcript for the video.\n',
f'Videos found: {len(rows)}. Transcripts saved: {sum(1 for r in rows if os.path.exists(T+r[0]+".txt"))}.\n',
f'The chapters cite {ncited} of the {len(rows)} videos. The column "Cited" gives the number of [VID] tags in the chapters that name the video. An empty cell means that no chapter cites the video.',
'[Appendix D](#appendix-d-source-register) lists the sources that are not videos.\n',
'The videos are also in two public YouTube playlists. The playlists hold the state of 2026-11-28: 442 cited videos and 120 videos that no chapter cited.\n',
'| Playlist | What it holds | Link |',
'|---|---|---|',
'| "ServiceNow UI Builder: reference videos" | The 442 videos that the chapters cite | [playlist](https://www.youtube.com/playlist?list=PLblx95UCpIpI) |',
'| "ServiceNow UI Builder: more to explore" | The 120 videos that the search found and no chapter cites | [playlist](https://www.youtube.com/playlist?list=PLMOq06TVc46g) |',
'',
'A later edit of the chapters can change the count in the column "Cited". The playlists do not change by themselves.\n']
def sect(name,sel):
    out.append(f'\n## {name}\n\n| Video | Channel | Minutes | Notes | Cited |\n|---|---|---|---|---|')
    for i,ch,d,dt,t in sorted(sel,key=lambda r:(r[1],r[4])):
        t,ch=title(i,t,ch)
        try: mins=str(round(float(d)/60))
        except: mins=''
        st=('batch_'+batch[i]) if i in batch else ('No transcript' if not os.path.exists(T+i+'.txt') else 'saved, not digested')
        out.append(f"| [{t.replace('|','-')}](https://www.youtube.com/watch?v={i}) | {ch.replace('|','-')} | {mins} | {st} | {cites.get(i,'')} |")
sect('ServiceNow Dev Program core series ("You & I Builder Live!" and "UI Builder Bytes")',[r for r in rows if r[0] in core])
sect('Other videos',[r for r in rows if r[0] not in core])
open(R+'monograph/appB-videos.md','w').write('\n'.join(out)+'\n'); print(len(rows))
