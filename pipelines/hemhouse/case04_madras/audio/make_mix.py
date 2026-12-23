"""Cue sheet: effects 12 to 19 dB under the voice, music 26 under."""
import json,math
f=lambda n,at,d:dict(file=f'sounds/{n}.wav',at=at,under_voice_db=d)
c=lambda at,do,fade:dict(at=at,do=do,fade=fade)
x=[f('step',round(math.pi*(i+.5)/7,3),17) for i in range(4)]
x+=[f('whoosh','new:shirt-0.22',18),f('splash','new:shirt+0.22',17),f('door','new:whites+0.1',14),f('washer','new:whites+0.35',17),f('bell','pink.start-0.42',16),
f('look1','pink:towel-0.05',17),f('look2','pink:socks-0.05',17),f('look3','pink:interview-0.05',15),
f('steam','iron:ironed',18),f('steam','iron:twice-0.05',16),f('ticks','iron.end+0.14',15),f('scream','b_hour.end+0.06',-6),
f('stamp','same.start-0.05',15),f('deflate','same:disaster',17),f('look1','warn:warned-0.05',18),f('pages','warn:importer+0.3',18),f('thud','warn:forgot-0.02',10),
f('pages','sue.start+0.1',15),f('pages','sue.start+0.75',15),f('whoosh','follow.start-0.12',18),f('pop','follow:follow',12),
f('whoosh','mir.start-0.12',18),f('stamp','ads:guaranteed-0.02',7),f('stamp','ads:bleed-0.02',6),f('cheer','all.start-0.05',14),
f('warm','lit:lit-0.05',12),f('pop','lit:whole',18),f('door','b_job.start-0.28',10),f('cheer','b_job.start',12),
f('whoosh','acc:find-0.12',18),f('chime','acc:hue',14),f('flick','send:who',17),f('chime','send:amazing',16),f('deflate','send:sometimes-0.05',10),
f('whoosh','make:this',17),f('chime','make:always',13)]
T={l['id']:l for l in json.load(open('audio/timing.json'))['lines']}
x+=[f('step',round(T['b_next']['start']-.4+i*.22,3),14) for i in range(3)]+[f('pop','b_next.end+0.1',18)]
for q in x:
    if any(k in q['file'] for k in('washer','bell','steam','ticks','scream','deflate','pages','cheer','warm','splash')): q['align']='start'
m=dict(music=dict(file='sounds/bed.wav',under_voice_db=26,duck_db=5,fade_in=.2,fade_out=.2,cues=[c('pink:socks','out',.3),c('same.start-0.1','in',.2),c('warn:forgot-0.1','out',.05),c('sue.start-0.1','in',.3),c('ads:guaranteed-0.1','out',.05),c('all.start-0.05','in',.1),c('saw.start-0.1','out',.4),c('lit:lit','in',.6),c('send:sometimes-0.1','out',.05),c('make.start-0.1','in',.3),c('b_next.start-0.3','out',.2)]),sfx=x,ambience=dict(file='sounds/air.wav',under_voice_db=42),target_lufs=-14,true_peak=-1.5)
json.dump(m,open('audio/mix.json','w'),indent=1)
