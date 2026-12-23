"""Cue sheet for the told version: effects 12 to 19 dB under the voice, music 26 under."""
import json
f=lambda n,at,d:dict(file=f'sounds/{n}.wav',at=at,under_voice_db=d)
c=lambda at,do,fade:dict(at=at,do=do,fade=fade)
T=json.load(open('audio/timing.json'));L={l['id']:l for l in T['lines']}
def w(i,word,k=1):
    n=lambda s:''.join(ch for ch in s.lower() if ch.isalnum());return [q['start'] for q in L[i]['words'] if n(q['w'])==word][k-1]
t=lambda v:round(v,3)
x=[f('step',a,18) for a in(.22,.67,1.12)]+[f('steam','open:ironed-0.05',18),f('steam','open:twice-0.05',17),f('chime','open:helpful-0.05',16),
f('whoosh','open:red-0.3',18),f('splash','open:red+0.14',17),f('door','open:one+0.2',15),f('washer','open:one+0.35',18),
f('door','pink:open',16),f('look1',t(w('pink','pink',2)),17),f('look2',t(w('pink','pink',3)),17),f('look3','pink:shirt',15),f('deflate','pink:oh-0.32',18),
f('scream',t(T['scream']),-6),f('whoosh','ny.start-0.08',18),f('deflate','ny:exact',18),f('stamp','ny:1958-0.04',12),f('pop','ny:madras-0.1',18),f('look1','ny:warned-0.05',18),f('pages','ny:importer',18),f('thud','ny:forgot-0.02',11),
f('stamp','fury:furious-0.02',15),f('splash','fury:clothes',17),f('step','fury:the+0.0',17),f('step','fury:lawyers',17),f('step','fury:lawyers+0.22',17),f('pages','fury:sue-0.1',14),f('thud','fury:sue',14),
f('deflate','turn:sorry-0.05',15),f('stamp','turn:nope-0.05',11),f('pop','turn:follow',12),f('chime','turn:genius-0.1',14),f('whoosh','turn:one-0.1',18),f('thud','turn:wrong',15),f('whoosh','turn:put-0.1',17),f('thud','turn:put+0.42',14),f('pop','turn:ad-0.04',15),
f('stamp','ad:guaranteed-0.02',9),f('stamp','ad:bleed-0.02',8),f('chime','ad:special-0.05',13),f('whoosh','why:every-0.1',18),f('splash','why:wash-0.05',16),f('splash','why:new-0.05',16),f('pop',t(w('why','new',2)-.05),14),f('washer','want.start',18),f('splash','want:bleed',16),f('pages',t(w('want','thousands')-.1),14),f('pages',t(w('want','requests')),14),f('cheer','want:thousands',15),
f('pop',t(w('want','same')+.12),15),f('thud',t(w('want','same',2)),15),f('flick','want:just',17),f('chime','want:reason',14),
f('look3','bro.start',19),f('pop','bro:put-0.05',17),f('warm','bro:lit-0.05',13),f('pop','bro:whole',18),f('door','b_job.start-0.15',12),f('cheer','b_job.start',13),
f('whoosh','hue:you-0.1',18),f('chime','hue:hue',15),f('flick','send:who',18),f('chime','send:amazing',17),f('deflate','send:sometimes-0.05',13),f('whoosh','send:this-0.1',18),f('chime','send:to',16)]
x+=[f('step',t(L['b_next']['start']-.1+i*.2),15) for i in range(3)]+[f('pop','b_next.end+0.1',18)]
for q in x:
    if any(k in q['file'] for k in('washer','steam','scream','deflate','pages','cheer','warm','splash')): q['align']='start'
m=dict(music=dict(file='sounds/bed.wav',under_voice_db=26,duck_db=5,fade_in=.2,fade_out=.3,cues=[c('pink:everything','out',.4),c('ny.start','in',.2),c('ny:forgot-0.1','out',.05),c('fury.start-0.1','in',.2),c('turn.start-0.05','out',.3),c('turn:hit-0.05','in',.3),c('ad:guaranteed-0.1','out',.05),c('ad:like','in',.2),c(t(w('want','same')-.1),'out',.1),c('bro.start-0.1','out',.4),c('bro:lit','in',.6),c('send:sometimes-0.1','out',.05),c('send:to-0.1','in',.3)]),sfx=x,ambience=dict(file='sounds/air.wav',under_voice_db=42),target_lufs=-14,true_peak=-1.5)
json.dump(m,open('audio/mix.json','w'),indent=1)
