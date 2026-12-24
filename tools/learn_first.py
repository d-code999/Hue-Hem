"""Learn before you make: what already works on YouTube for this topic, from public pages. Free, no login, no key.
   python3 tools/learn_first.py "denim history shorts" "why jeans were banned" [--top 6]
Prints, for each search, the most viewed Shorts; then for the best ones: likes per 1,000 views and the top comments.
Never put a person's name, email or an unreleased title of ours in a search."""
import re,json,sys,urllib.request,urllib.parse,concurrent.futures as cf
H={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en','Cookie':'SOCS=CAI'}
C={"context":{"client":{"clientName":"WEB","clientVersion":"2.20261201.00.00","hl":"en","gl":"US"}}}
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k:yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for b in o:yield from walk(b,k)
def num(s):
    m=re.search(r'(\d[\d.,]*)\s*(K|M|B|thousand|million|billion)?',s or '',re.I)
    return int(float(m[1].replace(',','').rstrip('.'))*{'k':1e3,'t':1e3,'m':1e6,'b':1e9}.get((m[2] or ' ')[0].lower(),1)) if m else 0
def search(s):
    u='https://www.youtube.com/results?gl=US&hl=en&search_query='+urllib.parse.quote(s)
    h=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read().decode()
    d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)[1]);r={}
    for v in walk(d,'shortsLockupViewModel'):
        t=v.get('accessibilityText','');i=next(walk(v,'videoId'),None);w=re.findall(r'(\d[\d.,]* ?\w*) views',t)
        if i and w:r[i]=(num(w[-1]),re.sub(r', [\d.,]+ ?\w* views.*','',t))
    return s,sorted(((v,i,t) for i,(v,t) in r.items()),reverse=True)
def post(b):
    r=urllib.request.Request('https://www.youtube.com/youtubei/v1/next?prettyPrint=false',data=json.dumps({**C,**b}).encode(),headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(r,timeout=25).read())
def detail(v):
    try:
        d=post({'videoId':v});tk=next((next(walk(s,'token'),None) for s in walk(d,'itemSectionRenderer') if s.get('sectionIdentifier')=='comment-item-section'),None)
        likes=next((x.get('title') for x in walk(d,'buttonViewModel') if x.get('iconName')=='LIKE' and x.get('title')),'');c=[]
        if tk:c=[(num(e.get('toolbar',{}).get('likeCountNotliked','')),e['properties']['content']['content'].replace('\n',' ')) for e in walk(post({'continuation':tk}),'commentEntityPayload')]
        return v,num(likes),sorted(c,reverse=True)[:5]
    except Exception as e:return v,0,[(0,'could not read: '+repr(e)[:60])]
if __name__=='__main__':
    a=sys.argv[1:];top=6
    if '--top' in a:i=a.index('--top');top=int(a[i+1]);del a[i:i+2]
    if not a:sys.exit(__doc__)
    best={}
    with cf.ThreadPoolExecutor(4) as ex:
        for s,r in ex.map(search,a):
            print(f'\n## {s}')
            for v,i,t in r[:7]:print(f'{v:>11,}  {i}  {t[:100]}');best[i]=(v,t)
        B=sorted(((v,i,t) for i,(v,t) in best.items()),reverse=True)[:top]
        for (v,i,t),(_,l,c) in zip(B,ex.map(detail,[b[1] for b in B])):
            print(f'\n-- {t[:90]} | {v:,} views | likes per 1,000: {1000*l/v:.0f}' if v else t)
            for n,x in c:print(f'   {n:>6,}  {x[:170]}')
