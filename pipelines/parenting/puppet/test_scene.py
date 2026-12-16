import sys, math, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, '.')
from puppet import Puppet
from PIL import Image, ImageFilter, ImageDraw
EP = '/home/user/parenting/ep01final'; T0, T1 = 12.5, 30.5; FPS = 30; W, H = 1920, 1080
L = {l['id']: l for l in json.load(open(f'{EP}/build/lines.json'))}
rel = lambda k: (L[k]['start']-T0, L[k]['end']-T0)
# --- lip sync envelope from the voice track (Arav's lines only)
vo, sr = sf.read(f'{EP}/build/vo.wav', dtype='float32')
if vo.ndim > 1: vo = vo.mean(1)
seg = vo[int(T0*sr):int(T1*sr)]; hop = sr//FPS; nf = int((T1-T0)*FPS)
op = np.zeros(nf); rnd = np.zeros(nf)
for i in range(nf):
    x = seg[i*hop:(i+1)*hop+hop//2]
    if len(x) < 64: continue
    op[i] = np.sqrt((x**2).mean())
    sp = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1/sr)
    band = (f > 150) & (f < 4000); rnd[i] = (sp[band]*f[band]).sum()/(sp[band].sum()+1e-9)
talk = np.zeros(nf)
for k in ('o3', 'o5'):
    a, b = rel(k); talk[int(a*FPS):int(b*FPS)+1] = 1
op = op/np.percentile(op[talk > 0], 95); op = np.clip((op-.12)/.88, 0, 1)*talk
op = np.convolve(op, [.25, .5, .25], 'same')
rnd = np.clip((1700-rnd)/900, 0, 1)
# --- background: blurred party shot
bg = Image.open('bg_party.png').convert('RGB').resize((int(W*1.15), int(H*1.15)), Image.LANCZOS)
p = Puppet('parts/ARAV', 'rig_ARAV.json')
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
o3a, o3b = rel('o3'); o5a, o5b = rel('o5'); o6a, o6b = rel('o6')
proc = subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -ss {T0} -t {T1-T0} -i {EP}/build/mix.wav -vf "vignette=PI/5,format=yuv420p" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -shortest /home/user/parenting/Puppet_Test_Arav.mp4', shell=True, stdin=subprocess.PIPE)
rng = np.random.default_rng(1); blinks = sorted(rng.uniform(0, T1-T0, 7))
for i in range(nf):
    t = i/FPS
    # walk in
    wu = min(1, t/2.8); x = -250+ (820+250)*(1-(1-wu)**1.6); walking = t < 2.8
    ph = t*2*math.pi*1.05
    P = {}
    if walking:
        P.update(legB=22*math.sin(ph), legF=-22*math.sin(ph), armB=-14*math.sin(ph), armF=14*math.sin(ph), bob=-9*abs(math.cos(ph)), head=2*math.sin(ph*2))
    else:
        settle = math.exp(-(t-2.8)*4)
        P.update(legB=4*settle*math.sin(ph), legF=-4*settle*math.sin(ph), bob=-3*math.sin(t*1.6)*0.5, armF=2*math.sin(t*1.3), armB=-2*math.sin(t*1.1))
        P['head'] = 3*math.sin(t*.9)+ (4*math.sin(t*3.2) if talk[i] else 0)
        # gesture on o3: casual hand flick
        g3 = ease((t-o3a)/.4)*(1-ease((t-o3b+.2)/.5)); P['armB'] += 28*g3*(0.7+.3*math.sin(t*5))
        # o5: lean in + raise hand "just ten minutes"
        g5 = ease((t-o5a+.3)/.5)*(1-ease((t-o6a-.6)/1.2))
        P['armB'] += 72*g5; P['lean'] = -5*g5
        P['head'] += -4*g5
    P['mouth'] = float(op[i]); P['round'] = float(rnd[i])
    smile = .45 if t < o6a+.2 else .45-ease((t-o6a-.2)/.8)*.75
    P['smile'] = smile
    P['blink'] = any(0 <= t-b < .12 for b in blinks) or (o6a+.25 < t < o6a+.4)
    # camera: slow push in after he stops
    z = 1.25+.08*ease((t-3)/12); cx = 820+(x-820)*.6
    fr = bg.copy(); ox = int((bg.width-W)/2 - (t*6)); oy = int((bg.height-H)/2)
    fr = fr.crop((ox, oy, ox+W, oy+H)).convert('RGBA')
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).ellipse([x-150, 870, x+130, 905], fill=(0, 0, 0, 110)); fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    p.draw(fr, x, 600, P)
    if z > 1.001:
        cw, ch = W/z, H/z; cx = min(max(cx, cw/2), W-cw/2); cy = min(500, H-ch/2); fr = fr.crop((cx-cw/2, cy-ch/2, cx+cw/2, cy+ch/2)).resize((W, H), Image.BICUBIC)
    proc.stdin.write(fr.convert('RGB').tobytes())
proc.stdin.close(); proc.wait(); print('ok')
