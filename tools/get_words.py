"""Read the spoken words of public YouTube videos, with times, to study how a script works. Free, no login.
   python3 tools/get_words.py VIDEO_ID [VIDEO_ID ...]      (needs yt-dlp: python3 -m pip install yt-dlp, or set YTDLP=/path)
One video every 4 seconds. If YouTube asks "are you a bot" or says 429 it stops: come back later, never work around it.
For study only: do not save transcripts in this repo or copy lines into ours."""
import sys,os,json,subprocess,tempfile,time
def main(ids):
    y=os.environ.get('YTDLP','yt-dlp')
    with tempfile.TemporaryDirectory() as d:
        for n,i in enumerate(ids):
            if n:time.sleep(4)
            p=subprocess.run([y,'-q','--skip-download','--write-auto-subs','--write-subs','--sub-langs','en-orig,en','--sub-format','json3','-o',d+'/%(id)s','--','https://www.youtube.com/watch?v='+i[-11:]],capture_output=True,text=True)
            f=next((x for x in(f'{d}/{i[-11:]}.{l}.json3' for l in('en-orig','en')) if os.path.exists(x)),None)
            if not f:
                print(i,'no words:',(p.stderr.strip().split('\n') or [''])[-1][:140])
                if '429' in p.stderr or 'not a bot' in p.stderr:sys.exit('Stopped: YouTube is refusing. Try later.')
                continue
            w=[((e['tStartMs']+s.get('tOffsetMs',0))/1000,s['utf8'].strip()) for e in json.load(open(f)).get('events',[]) for s in e.get('segs') or [] if s.get('utf8','').strip()]
            c=sum(len(x.split()) for _,x in w);t=w[-1][0]-w[0][0]+.4;o='';k=0
            for a,x in w:
                if a>=k:o+=f'\n[{int(a)}s]';k=a+10
                o+=' '+x
            print(f'\n## {i}: {c} words, {t:.0f} s, {c/t*60:.0f} a minute{o}')
if __name__=='__main__':
    main(sys.argv[1:]) if len(sys.argv)>1 else sys.exit(__doc__)
