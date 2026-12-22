"""Render every (character, expression, mouth, blink) pose to build/poses/*.png"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(__file__)); import chars
SIZE = {'HEM': (960, 1440), 'TIA': (960, 1440), 'PIN': (800, 960), 'MM': (960, 1440)}
def build(outdir, only=None):
    os.makedirs(outdir+'/svg', exist_ok=True); jobs = []
    for ch, ex in chars.E.items():
        for e in ex:
            for m in range(4):
                for bl in ([False, True] if m == 0 else [False]):
                    n = f'{ch}_{e}_{m}{"_b" if bl else ""}'; out = f'{outdir}/{n}.png'
                    if os.path.exists(out): continue
                    open(f'{outdir}/svg/{n}.svg', 'w').write(chars.pose(ch, e, m, bl))
                    w, h = SIZE[ch]; jobs.append(dict(svg=f'{outdir}/svg/{n}.svg', out=out, w=w, h=h))
    json.dump(jobs, open(f'{outdir}/jobs.json', 'w'))
    if jobs: subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'render_svgs.js'), f'{outdir}/jobs.json'], check=True)
    return len(jobs)
if __name__ == '__main__': print(build(sys.argv[1]))
