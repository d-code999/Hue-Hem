# The Hem House Ep 1 "The Intern" v4 (owner notes 17 Dec): plain English, NO Indian accent, chirpy and full of life.
# Story: Pinny narrates the intro (mystery + excitement) -> Tia arrives late -> "who hired you?" -> 3-question quiz
# (cost per wear, styling, sales): Tia tries hard, gets none right -> the blazer lesson -> hoodie -> card -> Mr. Markdown.
# Narrator and Pinny = Chatterbox default voice, as in the posted T-shirt-myth reel (no pitch shift).
# (id, speaker, text, exaggeration, cfg, gap before in s; negative = cut in)
REF = {  # timbre + accent references (edge-tts), made expressive by a bootstrap take in voice.py
 'HEM': ('en-GB-SoniaNeural', '-4%', '-6Hz', "Darling, I have dressed film stars, brides and ministers. I know exactly what you need, and it is never what you are holding."),
 'TIA': ('en-US-AvaMultilingualNeural', '+8%', '+6Hz', "Oh my God, you will not believe what happened today! I went to buy one thing, just one, and I came back with six bags!"),
 'MM':  ('en-GB-RyanNeural', '-8%', '-6Hz', "Hello there. Everything you see is on sale. Today only. Of course, it is always today only. That is the beauty of it."),
}
BOOT = {  # expressive lines voiced once in each timbre; the result becomes the reference for the real lines
 'HEM': "Oh, please. Darling, look at you. Fourteen bags, and not one thing worth wearing. Honestly? I'm impressed. Horrified, but impressed.",
 'TIA': "Oh my God, no way! Are you serious right now? Okay, okay, okay, I can totally do this. Wait, what? No! That is so unfair!",
 'MM':  "Oh, sweetie. You really thought you could leave? Seventy percent off. Ends tonight. Tick, tock. Tick, tock.",
}
POST = {'NAR': (1.0, 1.0, 'equalizer=f=200:t=q:w=1:g=2'), 'PIN': (1.03, 1.0, ''), 'HEM': (1.0, 1.0, ''), 'TIA': (1.0, 1.04, ''), 'MM': (0.96, 1.0, '')}
L = [
 ('n1','NAR',"Psst. Come closer. Let me tell you a story.",.7,.35,0),
 ('n2','NAR',"This is Ms. Hem. For fifteen years, she dressed India's biggest stars. Red carpets, magazine covers, the wedding of the year... all her.",.65,.35,.25),
 ('n3','NAR',"And then one night, right at the top, she walked away from all of it. Nobody knows why.",.7,.35,.3),
 ('n4','NAR',"Now she runs a tiny workshop called the Hem House. Strict rules. Perfect taste. Zero patience.",.65,.35,.3),
 ('p1','PIN',"And this... is me! Pinny! I hold the pins. And all the gossip.",.85,.3,.25),
 ('n5','NAR',"And today? A brand new intern is joining. Let's see how long she lasts.",.7,.35,.3),
 ('t1','TIA',"Hi! Hey! Oh my God, I'm so sorry I got late! I'm Tia, your new intern!",.85,.3,.6),
 ('h1','HEM',"You're late.",.5,.5,.2),
 ('t2','TIA',"I know, I know! My phone just would not stop buzzing. I have, like, fourteen shopping apps.",.8,.3,.1),
 ('h2','HEM',"Fourteen. Wonderful.",.55,.45,.3),
 ('h3','HEM',"Who hired you in the first place?",.6,.4,.15),
 ('p2','PIN',"Umm... ma'am? You did.",.8,.3,.15),
 ('h4','HEM',"Then let me find out if I made a mistake. Three questions.",.55,.45,.25),
 ('t3','TIA',"A quiz? On day one? Okay. Okay! I'm ready.",.85,.3,.1),
 ('h5','HEM',"Question one. What is cost per wear?",.55,.45,.2),
 ('t4','TIA',"Umm... the cost... of wearing it? Like... the dry cleaning bill?",.8,.3,.15),
 ('h6','HEM',"Nope. Completely wrong.",.5,.5,.15),
 ('p3','PIN',"Wrong, but so confident! Just like every uncle giving cricket advice to the TV.",.85,.3,.1),
 ('h7','HEM',"Question two. One black blazer. How many outfits can you make with it?",.55,.45,.2),
 ('t5','TIA',"One? Because... it's one blazer?",.8,.3,.15),
 ('h8','HEM',"At least ten.",.55,.45,.15),
 ('t6','TIA',"Ten?!",.9,.3,.05),
 ('h9','HEM',"Last one. A sale says seventy percent off. What do you do?",.55,.45,.2),
 ('t7','TIA',"Buy it fast! Before it's gone!",.9,.3,.1),
 ('h10','HEM',"You close the app.",.55,.45,.2),
 ('p4','PIN',"Zero out of three! Even our tailor does better, and his only answer is, come next Tuesday.",.85,.3,.15),
 ('t8','TIA',"Okay, that's fair. But I tried! Please, just teach me.",.75,.3,.15),
 ('h11','HEM',"Fine. Lesson one. This blazer cost four thousand rupees. How much did it really cost me?",.55,.45,.3),
 ('t9','TIA',"Umm... four thousand rupees?",.75,.3,.1),
 ('h12','HEM',"No. Much less.",.5,.5,.05),
 ('t10','TIA',"Oh, come on, just tell me!",.85,.3,.1),
 ('h13','HEM',"Twenty rupees.",.6,.45,.3),
 ('t11','TIA',"What?!",.9,.3,.05),
 ('h14','HEM',"I've worn it two hundred times. That's twenty rupees a wear. That, darling, is cost per wear.",.6,.4,.2),
 ('t12','TIA',"Okay... but I've worn my old college hoodie, like, three hundred times.",.75,.3,.3),
 ('h15','HEM',"Then that hoodie is the smartest thing you own. Don't let it go to your head.",.55,.45,.25),
 ('t13','TIA',"Yay! Okay, I'll just buy one tiny thing... wait. Where's my credit card?",.85,.3,.3),
 ('p5','PIN',"Card? What card? I'm just keeping it safe. Like mummy kept my Diwali money. Twenty years. Still keeping it.",.85,.3,.2),
 ('n6','NAR',"But somewhere, inside Tia's phone... someone was listening.",.75,.35,.7),
 ('m1','MM',"Seventy percent off. Ends tonight, sweetie.",.8,.35,.5),
 ('h16','HEM',"Oh no. Not him.",.6,.45,.3),
 ('n7','NAR',"Next time... on The Hem House.",.7,.35,.4),
]
