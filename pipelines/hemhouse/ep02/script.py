# The Hem House Ep 2 "70% Off": five real sale traps, each played by Mr. Markdown, exposed by Ms. Hem, with a fix to save.
# Facts (sources in brand/episodes/ep02_70_off.md):
#  - Bigger gap between the crossed-out "was" price and the sale price -> bigger perceived discount -> more likely to buy (J. Marketing Research 2021).
#  - India's CCPA "Guidelines for Prevention and Regulation of Dark Patterns, 2023" (30 Nov 2023) list 13 dark patterns, incl. false urgency,
#    basket sneaking, drip pricing, confirm shaming.
#  - National Consumer Helpline: call 1915, WhatsApp 8800001915.
# Same voices as Ep 1 v4 (build/ref copied). (id, speaker, text, exaggeration, cfg, gap before)
REF = {
 'HEM': ('en-GB-SoniaNeural', '-4%', '-6Hz', ''), 'TIA': ('en-US-AvaMultilingualNeural', '+8%', '+6Hz', ''), 'MM': ('en-GB-RyanNeural', '-8%', '-6Hz', ''),
}
BOOT = {'HEM': '', 'TIA': '', 'MM': ''}   # boot refs already exist from Ep 1
POST = {'NAR': (1.0, 1.0, 'equalizer=f=200:t=q:w=1:g=2'), 'PIN': (1.03, 1.0, ''), 'HEM': (1.0, 1.0, ''), 'TIA': (1.0, 1.04, ''), 'MM': (0.96, 1.0, '')}
L = [
 ('n1','NAR',"Psst. Last time, Tia scored zero out of three. Today, she has a brand new plan. A seventy percent off sale. What could possibly go wrong?",.75,.35,0),
 ('t1','TIA',"Ma'am, look! Seventy percent off! I'm saving so much money today!",.85,.3,.5),
 ('m1','MM',"Ends in ten minutes, sweetie. Tick tock.",.8,.35,.2),
 ('h1','HEM',"Give me that phone. Darling, this isn't a sale. It's a trap. Five traps, actually.",.6,.4,.3),
 ('p1','PIN',"Five traps?! That's more traps than a Bollywood villain's secret hideout!",.85,.3,.15),
 ('h2','HEM',"Here is the first trap.",.55,.45,.3),
 ('m2','MM',"Was two thousand nine hundred and ninety-nine. Now? Just eight ninety-nine!",.8,.35,.15),
 ('h3','HEM',"Was it, though? That big crossed-out price is there to make the deal feel bigger. Research shows the bigger that gap looks, the more likely we are to buy.",.6,.4,.2),
 ('h4','HEM',"So forget the percent. Look at the final price, and check it on two other sites.",.6,.4,.15),
 ('h5','HEM',"Now, the second trap.",.55,.45,.3),
 ('m3','MM',"Hurry! Only two left! Sale ends in nine minutes!",.85,.35,.15),
 ('h6','HEM',"Fake timers. Fake only two left. It's called false urgency, and India's consumer authority named it a dark pattern in 2023.",.6,.4,.2),
 ('t2','TIA',"Wait, what? There are actual rules for this?",.85,.3,.1),
 ('h7','HEM',"Thirteen dark patterns, darling. The fix? Close the app. If you still want it tomorrow, then we talk.",.6,.4,.15),
 ('p2','PIN',"Ends tonight? Bro, this sale has ended every single night since twenty nineteen!",.85,.3,.15),
 ('h8','HEM',"Here is the third trap.",.55,.45,.3),
 ('m4','MM',"Oh, and I added a little something to your cart. A protection plan. Gift wrap. You're welcome.",.8,.35,.15),
 ('t3','TIA',"Hey! I didn't add that!",.9,.3,.1),
 ('h9','HEM',"That's basket sneaking. Extra things slipped into your cart without asking. Read your cart, line by line, before you pay.",.6,.4,.15),
 ('h10','HEM',"Next... trap number four.",.55,.45,.3),
 ('m5','MM',"Your total is eight ninety-nine. Plus a platform fee. Plus a handling fee. Plus a convenience fee.",.8,.35,.15),
 ('t4','TIA',"Convenient for who?!",.9,.3,.05),
 ('h11','HEM',"Drip pricing. A small price at the start, the real price at the very end. Always compare the final checkout price.",.6,.4,.15),
 ('p3','PIN',"Convenience fee! Even the auto driver doesn't charge me for coming to my area. Okay, he does. But at least he says it to my face!",.85,.3,.15),
 ('h12','HEM',"And the last trap.",.55,.45,.3),
 ('m6','MM',"Leaving so soon? Fine. Just click here. No thanks, I hate saving money.",.8,.35,.15),
 ('t5','TIA',"Ouch. Now I feel bad.",.75,.3,.1),
 ('h13','HEM',"That's confirm shaming. Guilt is not a discount. Click no, and feel nothing.",.6,.4,.15),
 ('t6','TIA',"Okay, okay! Check the final price. Compare two sites. Wait a day. Read the cart. And ignore the guilt!",.8,.3,.3),
 ('h14','HEM',"Finally. A correct answer. And if a site still tricks you, call nineteen fifteen. That's the National Consumer Helpline.",.6,.4,.2),
 ('m7','MM',"You'll be back, sweetie. You always come back.",.8,.35,.3),
 ('p4','PIN',"Save this before your next sale. Your bank balance will thank you.",.85,.3,.3),
 ('n2','NAR',"Next time on The Hem House... it's midnight. Tia is asleep. And someone... is in her room.",.75,.35,.4),
]
