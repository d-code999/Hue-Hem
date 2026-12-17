"""Synthesised sound effects + a light pizzicato music bed (no samples, no licences)."""
import numpy as np
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=.005, d=.3):
    t = np.arange(n)/SR; return np.minimum(1, t/a)*np.exp(-t/d)
def pluck(f, dur=.7, bright=.5):
    n = int(dur*SR); p = int(SR/f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = .996*(bright*buf[i % p]+(1-bright)*buf[(i+1) % p])
    return out*.6
def tom(f0, f1, dur=.22):
    n = int(dur*SR); t = np.arange(n)/SR; f = f0+(f1-f0)*t/dur; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n, .002, .09)
def noise(dur, d=.2, hp=True):
    n = int(dur*SR); x = rng.uniform(-1, 1, n)
    if hp: x = np.diff(np.concatenate([[0], x]))
    return x*env(n, .002, d)
def mix(parts, dur):
    o = np.zeros(int(dur*SR))
    for t0, s, g in parts:
        i = int(t0*SR); s = s[:len(o)-i]; o[i:i+len(s)] += s*g
    return o
def sting():   return mix([(0, pluck(392, .8, .3), .9), (.12, pluck(262, 1.0, .3), .9), (.12, pluck(131, 1.0, .2), .6)], 1.2)
def badum():   return mix([(0, tom(220, 150), .9), (.16, tom(170, 110), .9), (.36, noise(.7, .35), .35)], 1.1)
def pop():     n = int(.08*SR); t = np.arange(n)/SR; return np.sin(2*np.pi*(700+5000*t)*t)*env(n, .001, .03)*.7
def whoosh():
    n = int(.4*SR); x = rng.uniform(-1, 1, n); y = np.zeros(n); a = 0
    for i in range(n):
        k = .02+.25*np.sin(np.pi*i/n); a += k*(x[i]-a); y[i] = a
    return y*np.sin(np.pi*np.arange(n)/n)*1.6
def hit():     return mix([(0, tom(120, 50, .4), 1.0), (0, noise(.3, .08, False), .4)], .5)
def kaching():
    n = int(1.2*SR); t = np.arange(n)/SR; b = sum(np.sin(2*np.pi*f*t)*np.exp(-t/d) for f, d in [(2093, .5), (2637, .4), (3136, .35), (4186, .2)])
    return mix([(0, noise(.12, .03), .5), (.08, noise(.1, .03), .4), (.18, b*.25, 1)], 1.4)
def glitch():
    n = int(.6*SR); x = np.sign(np.sin(2*np.pi*np.cumsum(rng.choice([180, 360, 720, 90], n//2400+1).repeat(2400)[:n])/SR))
    return x*(rng.uniform(0, 1, n//1200+1).repeat(1200)[:n] > .35)*.25
def music(dur, bpm=104):
    """Sneaky-playful pizzicato walk in D minor with a soft brush beat."""
    beat = 60/bpm; o = np.zeros(int(dur*SR)); notes = [146.8, 174.6, 196.0, 220.0, 233.1, 220.0, 196.0, 174.6]
    top = [587.3, 0, 698.5, 0, 659.3, 587.3, 0, 523.3, 587.3, 0, 440.0, 0, 466.2, 440.0, 392.0, 0]
    cache = {}
    def pl(f, d, b):
        k = (f, d, b)
        if k not in cache: cache[k] = pluck(f, d, b)
        return cache[k]
    i = 0
    while i*beat < dur-1:
        t0 = i*beat; s = pl(notes[i % 8], .5, .35)*.55; j = int(t0*SR); s = s[:len(o)-j]; o[j:j+len(s)] += s
        f = top[i % 16]
        if f and (i//16) % 2 == 1:
            s = pl(f, .35, .5)*.25; s = s[:len(o)-j]; o[j:j+len(s)] += s
        br = noise(.12, .04)*.07; j2 = int((t0+beat/2)*SR); br = br[:len(o)-j2]; o[j2:j2+len(br)] += br
        i += 1
    return o
# ---- drama kit (v3) ----
def reverb(x, d=.35, taps=6):
    o = np.concatenate([x, np.zeros(int(1.2*SR))])
    for k in range(1, taps+1):
        j = int(k*.061*SR*(1+.13*k)); o[j:j+len(x)] += x*(.55**k)*(d/.35)
    return o
def dhum():   # Indian daily-soap zoom hit: deep boom + crash, big tail
    n = int(.9*SR); t = np.arange(n)/SR; b = np.sin(2*np.pi*(55+70*np.exp(-t*18))*t)*np.exp(-t*3.2)
    return reverb(b*1.0+noise(.9, .12, False)*.35+np.sin(2*np.pi*110*t)*np.exp(-t*6)*.4)*.8
def click():  n = int(.05*SR); return noise(.05, .006, False)*.8+np.concatenate([np.zeros(int(.012*SR)), noise(.038, .004, False)*.6])[:n]
def doorbell():
    n = int(1.6*SR); t = np.arange(n)/SR
    def bell(f): return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.5+k)) / k for k in (1, 2.76, 5.4))
    a = bell(659.3); b = bell(523.3); o = np.zeros(int(2.2*SR)); o[:n] += a*.4; j = int(.55*SR); o[j:j+n] += b*.4; return o
def heartbeat(beats=4, bpm=88):
    o = np.zeros(int(beats*60/bpm*SR+SR))
    for k in range(beats):
        for off, g in ((0, 1), (.22, .7)):
            j = int((k*60/bpm+off)*SR); s = tom(70, 40, .18)*g; o[j:j+len(s)] += s
    return o
def riser(dur=1.6):
    n = int(dur*SR); t = np.arange(n)/SR; x = rng.uniform(-1, 1, n); y = np.zeros(n); a = 0
    for i in range(n):
        k = .01+.4*(i/n)**2; a += k*(x[i]-a); y[i] = a
    tone = np.sin(2*np.pi*np.cumsum(200+800*(t/dur)**2)/SR)*.15
    return (y*1.5+tone)*(t/dur)**1.5
def drone(dur=6):
    n = int(dur*SR); t = np.arange(n)/SR; x = sum(np.sin(2*np.pi*f*t+np.sin(t*.7*k)) for k, f in enumerate((55, 55.4, 82.4, 110.3)))
    return x/4*np.minimum(1, t/1.5)*np.minimum(1, (dur-t)/1)*.6
def shimmer():
    o = np.zeros(int(1.6*SR))
    for k, f in enumerate((1046.5, 1318.5, 1568, 2093)):
        n = int(1.2*SR); t = np.arange(n)/SR; s = np.sin(2*np.pi*f*t)*np.exp(-t*3)*.18; j = int(k*.07*SR); o[j:j+n] += s
    return o
def boing():
    n = int(.45*SR); t = np.arange(n)/SR; f = 220+120*np.sin(2*np.pi*9*t)*np.exp(-t*5)+260*np.exp(-t*8)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)*.6
