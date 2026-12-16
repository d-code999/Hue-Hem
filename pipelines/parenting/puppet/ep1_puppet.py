"""Episode 1 'ना' as a cut-out puppet film. Picture only; audio + subtitles come from ep01final/build (mix.wav, ov.ass).
usage: ep1_puppet.py render T0 T1 OUT.mp4 | stills t1 t2 ..."""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, '/home/user/parenting/puppet')
from scene_kit import *
EP = '/home/user/parenting/ep01final'; BG = f'{PD}/bgs'
V = Voice(EP); s, e = V.s, V.e
AA, ME, D, M, B, A, P = (Char('ARAV', 'AA'), Char('MEERA', 'ME'), Char('DAD', 'D'), Char('MOM', 'M'),
                         Char('BUA', 'B'), Char('LARAV', 'A'), Char('PIHU', 'P'))
sn = math.sin
def win(t, a, b, fd=.3):  # 0..1 window weight
    return ease(min((t-a+fd)/fd, (b+fd-t)/fd, 1)) if a-fd <= t <= b+fd else 0
# ---------- pose helpers ----------
dance = lambda t: dict(armF=70+45*sn(t*6.3), armB=-40+40*sn(t*6.3+1.5), bob=-8*abs(sn(t*3.15)), head=5*sn(t*3.15), lean=-3*sn(t*3.15), legF=8*sn(t*3.15), legB=-8*sn(t*3.15), smile=.9)
tickle = lambda t: dict(armF=62+20*sn(t*15), armB=55+20*sn(t*15+1.2), lean=-9, bob=-4*abs(sn(t*7.5)), head=4*sn(t*7.5), smile=.9)
tickled = lambda t: dict(lean=10+7*sn(t*9), armF=45+35*sn(t*11), armB=-25+30*sn(t*11+1), head=9*sn(t*7), bob=-6*abs(sn(t*9)), smile=.8)
upset = lambda t: dict(lean=14+4*sn(t*10), armF=85+12*sn(t*13), armB=75+12*sn(t*12), head=-6+7*sn(t*8), bob=-5*abs(sn(t*10)), smile=0)
laugh = lambda t: dict(bob=-7*abs(sn(t*9)), head=6+4*sn(t*9), lean=4*sn(t*4.5), smile=1)
nod = lambda t: dict(head=-7*abs(sn(t*6)))
shake = lambda t: dict(head=10*sn(t*13))
namaste = dict(armF=24, armB=40, head=-7, lean=-6, smile=.8)
wave = lambda t: dict(armB=165+15*sn(t*9), smile=.9)
NOSMILE = dict(smile=0)
# ---------- props ----------
def ball_on(t0, t1):
    def pr(lay, ch, Pz, t):
        if t0 <= t < t1: ball_prop(lay, ch, Pz, t)
    return pr
# ---------- static images ----------
FONT = '/home/user/parenting/v3/fonts/Mukta-ExtraBold.ttf'
def title_card():
    im = Image.new('RGB', (2048, 1152)); d = ImageDraw.Draw(im)
    for y in range(1152): d.line([0, y, 2048, y], fill=(int(12+10*y/1152), int(12+6*y/1152), int(22+14*y/1152)))
    f = ImageFont.truetype(FONT, 420); d.text((1024, 520), 'ना।', font=f, fill=(225, 45, 55), anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
    return im.convert('RGBA')
mom_ghost = Image.open(f'{PD}/parts/MOM/piece0.png').convert('RGBA'); mom_ghost = mom_ghost.resize((int(mom_ghost.width*1.05), int(mom_ghost.height*1.05)))
glow = mom_ghost.filter(ImageFilter.GaussianBlur(30))
def echo_post(img, t):
    w = win(t, s('e3')-.1, e('e3')+.1, .45)
    if w <= 0: return img
    img = desat(img, .6*w, .25*w)
    g = Image.new('RGBA', img.size); g.alpha_composite(Image.new('RGBA', glow.size, (255, 210, 150, 0)), (0, 0))
    lay = Image.new('RGBA', img.size); x, y = 160, 160
    gl = glow.copy(); gl.putalpha(gl.getchannel('A').point(lambda v: int(v*.9*w)))
    lay.alpha_composite(Image.composite(Image.new('RGBA', gl.size, (255, 220, 160, 255)), Image.new('RGBA', gl.size), gl.getchannel('A')), (x, y))
    mg = mom_ghost.copy(); mg.putalpha(mg.getchannel('A').point(lambda v: int(v*.62*w)))
    lay.alpha_composite(mg, (x, y))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')
# ---------- scenes ----------
def build():
    S = []
    F = 1072  # feet line on rooftop
    # 1 PARTY (o1-o6) and 2 FREEZE (o7-o9)
    aa = Track(AA, [(0, 860, F), (s('o5')-.1, 860, F), (s('o5')+1.1, 990, F)], face=[(0, 1)], scale=.95,
               poses=[(0, s('o3')-.4, dance, .4), (s('o3'), e('o3'), dict(armF=55, head=4, smile=.7), .3),
                      (s('o5'), e('o5'), lambda t: dict(armF=75+8*sn(t*5), lean=-5, smile=.8, head=5), .3), (e('o6')-.4, 31, NOSMILE, .2)])
    me = Track(ME, [(0, 1560, F+8), (14.2, 1560, F+8), (16.6, 1280, F+8), (s('o6')-.2, 1280, F+8), (s('o6')+.9, 1330, F+8)],
               face=[(0, -1)], scale=.95, walk_speed=1.1,
               poses=[(0, 14, dict(smile=.7), 0), (s('o4'), e('o4'), dict(armF=35, head=-3, smile=.2), .3),
                      (s('o6'), 31, dict(armF=12, armB=8, lean=6, head=-5, smile=0), .25)])
    cam1 = [(0, 1.6, 860, 560), (6.5, 1.4, 900, 600), (12.5, 1.0, 1024, 576), (15.2, 1.0, 1024, 576), (16.8, 1.3, 1080, 610),
            (s('o5'), 1.35, 1110, 600), (s('o6')-.2, 1.45, 1150, 590), (30.2, 1.8, 1280, 520)]
    S.append(Scene(0, 30.2, f'{BG}/rooftop.jpg', [aa, me], cam1, xfade=0))
    frz = lambda img, t: desat(img, .8*ease((t-30.2)/.5), .22*ease((t-30.2)/.5))
    S.append(Scene(30.2, 48.8, f'{BG}/rooftop.jpg', [aa, me], [(30.2, 1.8, 1280, 520), (32.2, 1.5, 1120, 560), (40.2, 1.9, 900, 470), (48.8, 2.3, 880, 450)],
                   post=frz, freeze=30.0, xfade=0))
    # 3 TITLE
    S.append(Scene(48.8, 51.0, title_card(), [], [(48.8, 1.0, 1024, 576), (51, 1.06, 1024, 576)], xfade=.4))
    # 4 LIVING ROOM: tickle, adults, lesson, mom (a1 - m8)
    Fk = 1075
    la = Track(A, [(0, 1180, Fk), (55, 1180, Fk), (57.3, 1030, Fk), (59, 1030, Fk), (71, 930, Fk), (98.6, 930, Fk)],
               face=[(0, -1), (s('m1')+.35, 1), (s('m5')-.3, -1), (e('m6')+.5, 1)],
               poses=[(51, 57.2, laugh, .3), (s('a2'), s('m1')+.1, tickle, .3), (s('m1')+.2, e('m1')+.6, dict(head=3, smile=0), .2),
                      (s('m2'), e('m2'), dict(head=8, armF=25, smile=.1), .3), (s('m3'), e('m4'), dict(head=9, smile=0), .3),
                      (s('m5'), e('m5'), dict(head=-6, smile=.2), .3), (s('m6'), e('m6')+2, dict(smile=.8), .3), (e('m6')+1, 130, dict(head=8, smile=.6), .5)])
    pi = Track(P, [(0, 880, Fk+5), (59, 880, Fk+5), (71, 790, Fk+5)], face=[(0, 1)],
               poses=[(51, 57.2, laugh, .3), (s('a2'), s('a5'), tickled, .3), (s('a5'), s('m1')+.1, upset, .3),
                      (s('m1')+.2, s('m6'), dict(head=-8, smile=0), .4), (s('m6'), 130, lambda t: dict(smile=.9, **nod(t)) if t < e('m6') else dict(smile=.9), .3)])
    bu = Track(B, [(0, 430, 925), (86.5, 430, 925), (91.5, -260, 925)], face=[(0, 1), (86.4, -1)], scale=.84, z=0,
               poses=[(72, 84.8, laugh, .4), (s('a7'), e('a7'), lambda t: dict(armF=50+10*sn(t*6), **laugh(t)), .3)])
    da = Track(D, [(0, 640, 930), (86.9, 640, 930), (92.3, -300, 930)], face=[(0, 1), (86.8, -1)], scale=.84, z=1,
               poses=[(72, 84.8, laugh, .4), (s('a8'), e('a8'), lambda t: dict(armF=95+10*sn(t*7), **laugh(t)), .3)])
    mo = Track(M, [(0, 2350, Fk-15), (96.9, 2350, Fk-15), (98.4, 1460, Fk-15), (100.2, 1300, Fk-15)], face=[(0, -1)], scale=.95,
               poses=[(s('m1'), e('m1'), dict(armF=40, head=-2, smile=0), .2), (s('m3'), e('m3'), dict(lean=-11, head=-7, armF=45, smile=.2), .5),
                      (s('m4'), e('m4'), lambda t: dict(lean=-9, armF=45, **nod(t)), .3), (e('m4')+.2, 130, dict(smile=.9, head=-4), .5)])
    def lesson_post(img, t):
        w = win(t, 85.2, 97.7, .8); img = desat(img, .45*w, .12*w) if w else img
        return img
    cam4 = [(51.0, 1.0, 1024, 576), (56.8, 1.08, 1024, 600), (57.9, 1.55, 960, 740), (s('a5'), 1.6, 900, 740), (s('a5')+1.2, 1.85, 830, 730),
            (72.0, 1.75, 860, 730), (79.0, 1.35, 900, 690), (80.3, 1.45, 560, 560), (84.6, 1.45, 560, 560), (85.6, 1.4, 900, 720),
            (97.3, 2.25, 930, 690), (98.4, 1.3, 1150, 650), (100.3, 1.45, 1100, 660), (103.0, 1.6, 1120, 640), (s('m5')-.3, 1.65, 1060, 660),
            (s('m5')+.6, 1.6, 860, 720), (118.7, 1.6, 880, 720), (129.9, 1.0, 1024, 576)]
    S.append(Scene(51.0, 130.3, f'{BG}/living.jpg', [bu, da, pi, la, mo], cam4, post=lesson_post, xfade=.6))
    # 5 COURTYARD: Bua visit (b1-b7)
    Fc = 1075; t0 = 130.3
    bu2 = Track(B, [(t0, 2350, Fc), (t0+1.5, 1640, Fc), (e('b6')+.6, 1640, Fc), (e('b6')+4.8, 760, 965), (157.7, 760, 965)],
                face=[(t0, -1), (s('b6')+.3, 1), (e('b6')+.5, -1)], scale=.95, walk_speed=1.0,
                alpha=lambda t: 1-ease((t-(e('b6')+4.2))/.8),
                poses=[(s('b1'), e('b1')+1.5, dict(armF=118, armB=108, lean=-4, smile=1), .4), (s('b3'), e('b4'), dict(smile=.5), .4),
                       (s('b6'), e('b6')+.5, dict(head=10, smile=0, armF=20, armB=20), .3)])
    la2 = Track(A, [(t0, 1270, Fc+5), (s('b2')-.2, 1270, Fc+5), (s('b2')+1.0, 980, Fc-40), (s('b5')-1.2, 980, Fc-40), (s('b5')-.1, 1210, Fc+5), (157.7, 1210, Fc+5)],
                face=[(t0, 1), (s('b2')-.25, -1), (s('b2')+1.05, 1), (e('b6')+.3, -1)], z=None,
                poses=[(s('b1'), s('b2'), dict(head=3, smile=.2), .2), (s('b2'), s('b5')-1.2, dict(head=-4, smile=0, lean=4), .3),
                       (s('b5'), e('b5')+.4, namaste, .3), (e('b6')+.5, 157.7, dict(head=9, smile=.8), .5)])
    mo2 = Track(M, [(t0, 1050, Fc-25), (157.7, 1050, Fc-25)], face=[(t0, 1), (s('b4')+2.3, -1), (s('b4')+3.6, 1)], scale=.95, z=1100,
                poses=[(s('b1'), s('b1')+2, dict(smile=.9), .3), (s('b4'), s('b4')+2.2, dict(armF=55, smile=.7), .3),
                       (s('b4')+2.3, e('b4'), dict(head=-7, armF=30, smile=.6), .3), (e('b6')+.5, 157.7, dict(armF=62, head=-6, smile=.9), .6)])
    da2 = Track(D, [(t0, 760, Fc-60), (157.7, 760, Fc-60)], face=[(t0, 1)], scale=.95, z=900,
                poses=[(s('b1'), s('b1')+2, dict(smile=.9), .3), (s('b3'), e('b3'), dict(armF=60, lean=-3, smile=.7), .3), (s('b6'), e('b6')+1, dict(head=-4, smile=.4), .3)])
    cam5 = [(t0, 1.0, 1024, 576), (t0+1.6, 1.3, 1380, 620), (s('b2')+.2, 1.3, 1200, 640), (s('b3'), 1.25, 1000, 600), (s('b4'), 1.4, 1030, 590),
            (s('b5')-.4, 1.5, 1300, 650), (s('b6'), 1.55, 1520, 570), (e('b6')+.5, 1.0, 1024, 576), (152.5, 1.0, 1024, 576), (157.6, 1.45, 1110, 630)]
    S.append(Scene(t0, 157.7, f'{BG}/courtyard.jpg', [da2, mo2, la2, bu2], cam5, xfade=.6))
    # 6 COURTYARD: ball (c1-c6)
    t0 = 157.7
    pi3 = Track(P, [(t0, 1380, Fc+5), (177.3, 1380, Fc+5)], face=[(t0, -1)], prop=ball_on(0, 999),
                poses=[(t0, 177.3, dict(armF=22, armB=18, smile=.6), 0), (s('c1'), e('c1')+.3, dict(lean=6, smile=0), .2),
                       (s('c4')-.1, e('c4')+.6, lambda t: dict(armF=22, armB=18, smile=0, **shake(t)), .15), (e('c5'), 177.3, dict(armF=22, armB=18, smile=.9), .4)])
    la3 = Track(A, [(t0, -250, Fc+5), (s('c1')+.9, 1120, Fc+5), (e('c5')+.3, 1120, Fc+5), (e('c5')+2.4, 860, Fc+5), (177.3, 860, Fc+5)],
                face=[(t0, 1), (s('c2')+.2, -1), (s('c3')-.2, 1), (e('c5')+.2, -1)], walk_speed=1.7,
                poses=[(s('c1')+.8, e('c1')+.2, dict(armF=85, lean=-6, smile=.9), .25), (s('c2')+.2, s('c3')-.3, dict(head=6, smile=0), .2),
                       (s('c3'), e('c3'), dict(head=4, armF=35, armB=50, smile=.5), .3), (s('c5'), e('c5'), lambda t: dict(smile=.6, **nod(t)), .2),
                       (e('c5')+2.4, 177.3, dict(head=9, smile=.8), .5)])
    da3 = Track(D, [(t0, 700, Fc-70), (177.3, 700, Fc-70)], face=[(t0, 1)], scale=.95, z=0,
                poses=[(s('c2'), e('c2'), dict(armF=30, head=-3, smile=.2), .3), (e('c5'), 177.3, dict(armF=55, head=-6, smile=.9), .5)])
    cam6 = [(t0, 1.15, 820, 620), (s('c1')+.9, 1.4, 1230, 650), (s('c2'), 1.15, 920, 610), (s('c3')-.2, 1.5, 1240, 650), (s('c4')-.3, 1.95, 1360, 580),
            (s('c5')-.3, 1.45, 1230, 650), (s('c6'), 1.0, 1024, 576), (176.9, 1.2, 860, 610)]
    S.append(Scene(t0, 177.3, f'{BG}/courtyard.jpg', [da3, pi3, la3], cam6, xfade=.6))
    # 7 TERRACE sunset (d1-d4)
    Ft = 1080; t0 = 177.3
    la4 = Track(A, [(t0, 1150, Ft), (197.0, 1150, Ft)], face=[(t0, -1)],
                poses=[(t0, s('d1')+1.5, dict(head=-5, smile=0), 0), (s('d2'), 197, dict(head=10, smile=.2), .6), (e('d4')-.6, 197, lambda t: dict(smile=.8, head=10+nod(t)['head']), .3)])
    da4 = Track(D, [(t0, -300, Ft-10), (t0+3.0, 860, Ft-10), (197, 860, Ft-10)], face=[(t0, 1)], scale=.95, walk_speed=.85,
                poses=[(s('d2'), e('d2'), dict(lean=-8, head=-7, armF=48, smile=.2), .6), (s('d3'), e('d3'), dict(head=4, lean=-3, armF=20, smile=0), .6),
                       (s('d4'), 197, dict(lean=-7, head=-6, armF=50, smile=.8), .5)])
    warm = lambda img, t: grade(img, (255, 140, 70), .07)
    cam7 = [(t0, 1.0, 1024, 576), (s('d2'), 1.3, 1010, 640), (s('d3'), 1.5, 1000, 590), (196.9, 1.75, 1010, 570)]
    S.append(Scene(t0, 197.0, f'{BG}/terrace.jpg', [da4, la4], cam7, post=warm, xfade=.7))
    # 8 BACK TO THE PARTY (e1-e6, f1-f2)
    t0 = 197.0
    aa5 = Track(AA, [(t0, 990, F), (s('e4')+.1, 990, F), (s('e4')+.9, 930, F), (235, 930, F)], face=[(t0, 1), (222.2, -1)], scale=.95,
                prop=phone_prop,
                poses=[(t0, s('e4'), dict(smile=0, head=-2), 0), (s('e4'), e('e4'), dict(armF=40, armB=32, lean=3, head=-4, smile=0), .3),
                       (s('e5')+.3, 219.5, lambda t: dict(armF=74, head=-8 if t < 214 else 2, smile=.4), .35), (e('e6'), 236, dict(smile=.9), .4),
                       (223.0, 225.4, wave, .3), (226.0, 236, dict(head=3, smile=.9), .4)])
    me5 = Track(ME, [(t0, 1330, F+8), (220.0, 1330, F+8), (226.0, -350, F+30)], face=[(t0, -1)], scale=.95, walk_speed=1.0, z=1200,
                poses=[(t0, s('e2'), dict(armF=12, armB=8, lean=5, smile=0), 0), (s('e2'), e('e2'), dict(armF=12, armB=8, head=-5, smile=0), .3),
                       (s('e6'), e('e6')+.4, dict(smile=1, head=5), .3), (218.4, 220.0, wave, .3), (220, 236, dict(smile=.9), .3)])
    cam8 = [(t0, 1.15, 1150, 600), (s('e2')-.2, 1.85, 1320, 520), (s('e3')-.1, 1.9, 1000, 470), (e('e3')+.3, 2.1, 980, 460), (s('e4'), 1.45, 1120, 600),
            (s('e5')+.3, 1.65, 990, 560), (s('e6')-.1, 1.7, 1300, 530), (218.4, 1.15, 1100, 600), (225.8, 1.15, 1000, 600), (228.8, 1.95, 935, 470)]
    S.append(Scene(t0, 229.0, f'{BG}/rooftop.jpg', [aa5, me5], cam8, post=echo_post, xfade=.8))
    # 9 MEMORY: terrace (f3)
    t0 = 229.0
    la6 = Track(A, [(t0, 1150, Ft), (236.5, 1150, Ft)], face=[(t0, -1)], poses=[(t0, 237, dict(head=10, smile=.8), 0)])
    da6 = Track(D, [(t0, 860, Ft-10), (236.5, 860, Ft-10)], face=[(t0, 1)], scale=.95, poses=[(t0, 237, dict(lean=-7, head=-6, armF=50, smile=.8), 0)])
    mem = lambda img, t: grade(desat(img, .25), (255, 160, 90), .12)
    S.append(Scene(t0, 236.4, f'{BG}/terrace.jpg', [da6, la6], [(t0, 1.75, 1010, 570), (236.4, 1.25, 1010, 600)], post=mem, xfade=1.0))
    # 10 FAMILY (g1-g3) with ball shared
    t0 = 236.4; Fk2 = 1075; give = s('g2')+3.2
    la7 = Track(A, [(t0, 860, Fk2), (257, 860, Fk2)], face=[(t0, 1)], prop=ball_on(0, give),
                poses=[(t0, give-1.2, dict(armF=22, armB=18, smile=.7), 0), (give-1.2, give+.2, dict(armF=70, lean=-5, smile=.9), .4), (give+.2, 257, laugh, .4)])
    pi7 = Track(P, [(t0, 1110, Fk2+5), (257, 1110, Fk2+5)], face=[(t0, -1)], prop=ball_on(give, 999),
                poses=[(t0, give-.6, dict(smile=.6, head=4), 0), (give-.6, give+.2, dict(armF=60, smile=.9), .3), (give+.2, 257, lambda t: dict(armF=22, armB=18, **laugh(t)), .3)])
    mo7 = Track(M, [(t0, 1420, 990), (257, 1420, 990)], face=[(t0, -1)], scale=.86, z=0, poses=[(t0, 257, dict(smile=.9, head=-4), 0)])
    da7 = Track(D, [(t0, 1640, 990), (257, 1640, 990)], face=[(t0, -1)], scale=.86, z=1, poses=[(t0, 257, dict(smile=.9, head=-3, armB=20), 0)])
    def fam_post(img, t):
        w = max(win(t, 236.7, 241.6, .4), win(t, 250.4, 256.8, .4))
        return ImageEnhance.Brightness(img).enhance(1-.45*w) if w else img
    S.append(Scene(t0, 257.0, f'{BG}/living.jpg', [mo7, da7, la7, pi7], [(t0, 1.15, 1120, 620), (257, 1.32, 1000, 650)], post=fam_post, xfade=.8))
    # 11 END: terrace wide
    t0 = 257.0
    S.append(Scene(t0, 269.5, f'{BG}/terrace.jpg', [Track(D, [(t0, 860, Ft-10), (270, 860, Ft-10)], face=[(t0, 1)], scale=.95, poses=[(t0, 270, dict(armF=50, smile=.8, head=-5), 0)]),
                                                     Track(A, [(t0, 1150, Ft), (270, 1150, Ft)], face=[(t0, -1)], poses=[(t0, 270, dict(head=10, smile=.8), 0)])],
                   [(t0, 1.35, 1010, 600), (269.5, 1.0, 1024, 576)], post=warm, xfade=.8))
    return S
if __name__ == '__main__':
    SC = build()
    if sys.argv[1] == 'render':
        render_chunk(SC, V, float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    else:
        out = '/tmp/claude-0/s/150566073075/scratchpad/st'
        ims = []
        for ts in sys.argv[2:]:
            t = float(ts); k = next((j for j, sc in enumerate(SC) if sc.start <= t < sc.end), len(SC)-1)
            ims.append(SC[k].frame(t, V).resize((640, 360)))
        cols = 4; rows = (len(ims)+cols-1)//cols; sheet = Image.new('RGB', (640*cols, 360*rows))
        for i, im in enumerate(ims):
            ImageDraw.Draw(im).text((8, 8), sys.argv[2+i], fill='yellow'); sheet.paste(im, ((i % cols)*640, (i//cols)*360))
        sheet.save(f'{out}_{sys.argv[1]}.jpg'); print('ok')
