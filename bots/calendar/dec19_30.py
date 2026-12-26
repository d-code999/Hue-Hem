# Content calendar 19-30 Dec 2026: 4 topics a day, each made as a YT Short AND an IG Reel (platform-adapted).
# Fields: id, day, slot, pillar, topic_ref, head (frame-1 headline), sub, vis (kind, a, b), char, bubble, open (first spoken line),
# beats (why / re-hook / payoff), share, comment, feature, src, caution, carousel (True = also the day's carousel)
P = {'C': 'Colour Truth', 'D': 'Fashion DNA', 'L': 'Label Truth', 'B': 'Before You Buy', 'S': 'Shape Myths'}
SLOTS = {1: 'YT 8:37 am · IG 10:07 am (Trial Reel)', 2: 'YT 12:37 pm · IG 1:37 pm (Trial Reel)', 3: 'YT 5:37 pm · IG 6:37 pm', 4: 'YT 8:37 pm · IG 9:07 pm'}
T = []
def t(day, slot, ref, head, sub, vis, char, bubble, open_, beats, share, comment, feature, src, caution='', carousel=False):
    T.append(dict(id=f'{day}-{slot}', day=day, slot=slot, pillar=P[ref[0]], ref=ref, head=head, sub=sub, vis=vis, char=char, bubble=bubble,
                  open=open_, beats=beats, share=share, comment=comment, feature=feature, src=src, caution=caution, carousel=carousel))

# ---- Sat 19 Dec
t(19,1,'C1',"Your colour season was built on European faces.","Dark hair + dark eyes = 'Winter'. That's almost every Indian.",('stamp','1980','Color Me Beautiful'),'ms_hem',"So most of India got one season.",
  "The colour test everyone's doing was designed in 1980, on European faces.",
  ["Color Me Beautiful (1980) sorted people by skin, hair and eyes; dark hair and eyes read as 'Winter'.","Re-hook: critics say it put almost every person of colour in one season; even its author called the seasons a 'convenient artifice'.","Payoff: depth isn't undertone. Indian skin needs its own map."],
  "Send to the friend who got 'Deep Winter' from a filter.","What season did the internet give you?","Colour analysis","Carole Jackson, Color Me Beautiful (1980); CBC 2023; 'Color analysis' (Wikipedia)","Critique the system, never the people using it.")
t(19,2,'D1',"England banned Indian prints. They were too good.","1686 France · 1700 & 1721 England's Calico Acts",('stamp','BANNED','1721'),'ms_hem',"Women were attacked in the street for wearing it.",
  "In 1721, England banned a fabric. It was Indian.",
  ["In the 1680s about a million pieces of Indian calico and chintz reached Europe a year; local weavers couldn't compete.","Re-hook: it got ugly. Women wearing it were attacked in the streets.","Payoff: the ban ended in 1774, once British mills could copy it. Imported was never automatically better."],
  "Send to the friend who thinks imported = better.","Which Indian fabric should we tell the story of next?","Fabric library","Calico Acts (Wikipedia); Cambridge Journal of British Studies, 'Calico Madams'","Pride, not jingoism. It was printed cotton (calico/chintz), not all cotton.",True)
t(19,3,'D8',"The white wedding dress was one queen's choice.","In India the 'right' bridal colour changes every few hundred km.",('vs','Red','Off-white + gold'),'tia',"Wait, white isn't only for mourning?",
  "In 1840 one queen wore white to her wedding, and the West copied her.",
  ["Before Queen Victoria (1840), brides wore their best dress in any colour; white then spread to those who could afford it (V&A).","Re-hook: India never had one rule. Red in many Hindu weddings, off-white kasavu in Kerala, red-and-white in Bengal.","Payoff: tradition is regional. Pick the red, maroon or gold that suits YOUR undertone."],
  "Send to the friend getting married this season.","What colour did the brides in your family wear?","Colour analysis","V&A, 'Queen Victoria and the white wedding dress'; Royal Collection Trust","Regional and respectful. No claims about mourning customs.")
t(19,4,'L2',"Is your 'Banarasi handloom' from a powerloom?","The government told Parliament powerloom is being sold as handloom.",('vs','Handloom','Powerloom'),'ms_hem',"Before you pay ₹15,000, ask for proof.",
  "Wedding season tip: your 'handloom' Banarasi might have come off a powerloom.",
  ["A government reply in Parliament says some powerloom products are sold as handloom; the Handloom Mark was created to stop it.","Re-hook: IIT-BHU even wove QR codes into Banarasi sarees (2021) because buyers can't tell the difference.","Payoff: ask for the Handloom Mark, the Silk Mark and the GI-registered seller. Powerloom is fine; the lie isn't."],
  "Send to whoever's buying the wedding sarees.","Have you ever found out your 'handloom' wasn't?","Fabric library · Scan & Decide","Lok Sabha reply (eparlib.nic.in AU732); Hindustan Times 25 Jul 2021 (IIT-BHU); TERI on Banarasi GI","Never name a shop. Teach the check.")
# ---- Sun 20 Dec
t(20,1,'B1',"Up to 1 in 4 fashion orders in India goes back.","Reason #1: fit. Reason #2: colour.",('bars','Fit 53%','Colour 16%'),'tia',"I return… a lot.",
  "I return… a lot. Turns out, so does India.",
  ["Industry estimates put Indian fashion returns at 20-25% (Unicommerce, via secondary sources). Verify the original first.","Re-hook: in a Coresight survey (US), 53% of returns were fit and 16% colour. And returns aren't free; not everything gets resold.","Payoff: three checks: your measurements vs the chart, your colours not the model's, the real fabric."],
  "Send to the friend who returns everything.","Fit or colour: what made you return last time?","Scan & Decide · Body shape · Colour analysis","Unicommerce via ClickPost (verify Business Standard original); Coresight Research","'Up to'; label the Coresight data as a US survey.",True)
t(20,2,'C2',"Same shade of brown. Opposite colours.","Depth is how deep your skin is. Undertone is what's underneath.",('swatch','Warm','Cool'),'tia',"My skin twin looks great in colours I can't wear!",
  "These two have the same skin depth, and need opposite colours.",
  ["Depth runs light to deep; undertone is warm, cool or neutral, and they're independent.","Re-hook: old systems read dark hair and eyes as one season, so 'skin twins' got the same palette.","Payoff: in daylight, hold a warm white and a cool white under your face. One makes skin clearer."],
  "Send to your skin-tone twin.","Warm, cool or no idea?","Colour analysis · Colour combo","CBC 2023 on inclusive colour analysis","Use two characters of similar depth; no lighter = better.")
t(20,3,'D3',"The bikini is named after a nuclear bomb test.","And no professional model would wear it.",('stamp','5 July 1946','Paris'),'ms_hem',"War shrank the swimsuit. A Frenchman named it.",
  "In 1946 a Paris engineer launched a swimsuit so small, no model would wear it.",
  ["1942: US wartime rationing cut fabric in women's swimwear by about 10%, and two-pieces spread.","Re-hook: 5 July 1946, Louis Réard named his design after the Bikini Atoll atomic test; a casino dancer, Micheline Bernardini, modelled it.","Payoff: not women's free choice, not a punishment. Rationing, then marketing. It only went mainstream in the 1960s."],
  "Send to the friend who loves fashion history.","Which garment's origin story should we tell next?","Body shape","National WWII Museum (2021); Library of Congress Law blog (2023); History.com","Characters only, nothing sexualised. Say the ~10% figure 'reportedly'.")
t(20,4,'S1',"Only about 8% of women are an 'hourglass'.","Fashion still designs for it.",('number','8%','hourglass · ~46% rectangle'),'tia',"So I'm… normal?",
  "Fashion designs for the hourglass. A study of 6,000 women found 8%.",
  ["NC State's SizeUSA analysis: about 46% rectangle, about 8% hourglass (US women).","Re-hook: move the tape a few centimetres and up to 40% of women change category.","Payoff: shapes are a starting point, not an identity. Dress your lines, not a label."],
  "Send to the friend who hates trial rooms.","Which body-shape 'rule' never worked for you?","Body shape","NC State / SizeUSA (Newswise)","US data; no weight talk, no before/after.")
# ---- Mon 21 Dec
t(21,1,'C5',"Your kurta isn't dull. The colour next to your face is.","A Paris chemist proved it in 1839.",('swatch','Same grey','Different look'),'ms_hem',"Your face changes with your dupatta.",
  "Paris, 1830s: weavers said a chemist's black dye was bad. It wasn't.",
  ["Michel Eugène Chevreul ran the dyes at the Gobelins tapestry works.","Re-hook: he found neighbouring colours change how a colour looks: simultaneous contrast (1839). It's happening to your face in every photo.","Payoff: the colour nearest your face decides how your skin reads. Same face, two dupattas: try it."],
  "Send to the friend who says 'I look ill in every photo'.","Which colour always makes you look tired?","Colour combo","Chevreul, De la loi du contraste simultané (1839), Project Gutenberg","",True)
t(21,2,'L1',"Your 'bamboo' T-shirt is probably rayon.","Walmart and Kohl's paid $5.5 million over this.",('number','$5.5M','in penalties, 2022'),'mr_markdown',"Bamboo sounds so natural, sweetie.",
  "Two giant US retailers paid five and a half million dollars over one word on a label.",
  ["April 2022: the US FTC/DOJ settled with Kohl's ($2.5M) and Walmart ($3M) for selling rayon as 'bamboo'.","Re-hook: the FTC said turning bamboo into soft fabric uses toxic chemicals and emits hazardous pollutants.","Payoff: read the small print. 'Bamboo viscose/rayon' vs 'bamboo lyocell' are not the same thing."],
  "Send to the friend who just bought 'bamboo' bedsheets.","Check your label: does it say viscose or rayon?","Fabric library","US DOJ press release, Apr 2022; FTC press release, Apr 2022","Don't name Indian brands.")
t(21,3,'B2',"A full wardrobe and 'nothing to wear'?","We wear each piece 36% fewer times than 15 years ago.",('number','-36%','wears per garment'),'tia',"That's literally me every morning.",
  "Your wardrobe is full and you have nothing to wear. There's data on that.",
  ["Ellen MacArthur Foundation (2017): wears per garment fell 36% in 15 years while production doubled.","Re-hook: a 2019 UK survey found about a third of wardrobe items unworn. The problem isn't too few clothes; it's clothes that don't work together.","Payoff: before you buy, can it make 3 outfits with what you already own?"],
  "Send to the friend who says 'I have nothing to wear'.","Count it: how many unworn pieces are in your wardrobe?","Style a piece","Ellen MacArthur Foundation, A New Textiles Economy (2017); Cancer Research UK survey (2019)","UK data; say so.")
t(21,4,'D2',"'Khaki' is a Hindustani word.","The first khaki uniforms were reportedly dyed with mud.",('stamp','Peshawar','1840s'),'ms_hem',"Your chinos speak Hindustani.",
  "Every pair of chinos you own is speaking Hindustani.",
  ["Khak means dust or soil (Persian); khaki means dust-coloured.","Re-hook: in the 1840s, the Corps of Guides at Peshawar reportedly dyed white cotton with mud as camouflage. By 1898 the US Army had adopted khaki.","Payoff: khaki flatters some undertones and washes out others. Know which you are."],
  "Send to the friend who lives in khaki chinos.","Khaki: yes or never?","Colour analysis","National Geographic, 'The surprising colonial history of khakis'","A colonial army story: neutral, no glorifying.")
# ---- Tue 22 Dec
t(22,1,'S2',"'Apple' and 'pear' were medical terms, not fashion.","A French doctor in 1947 was studying heart risk.",('stamp','1947','Marseille'),'tia',"I've been sorted by a medical chart?",
  "A French doctor in 1947 was studying heart risk, not your jeans.",
  ["Dr Jean Vague described 'android' vs 'gynoid' fat distribution as a health-risk marker (1947).","Re-hook: fashion later borrowed fruit labels, and they stuck to people for life.","Payoff: a shape label describes where weight sits today, not who you are. Style by lines and proportions."],
  "Send to someone who's been called a 'pear'.","Should we retire fruit labels? Yes or no?","Body shape","Jean Vague (1947), via Taylor & Francis knowledge base","No health or weight advice.")
t(22,2,'L6',"Linen creases. That's the point.","Creases are hydrogen bonds re-forming in the shape you sat in.",('swatch','Linen','Breathes'),'ms_hem',"Creased linen is honest linen.",
  "You won't buy linen because it creases? Here's the chemistry.",
  ["Linen is cellulose; its chains hold shape with weak hydrogen bonds.","Re-hook: moisture and pressure break them and they re-form bent. 'Wrinkle-free' shirts get a resin finish to stop that.","Payoff: heat and steam reset the bonds. For Indian summers, a few creases mean a breathable plant fibre."],
  "Send to the friend who won't buy linen because it creases.","Linen creases: love or hate?","Fabric library","The Conversation (2017), 'How chemistry can make your ironing easier'","Don't claim resin finishes are harmful.",True)
t(22,3,'C6',"In 2020, India's biggest fairness cream dropped one word.","Did our colour advice change with it?",('stamp','2020','Fair → Glow'),'tia',"Wear this, you'll look fairer… I heard that a lot.",
  "In 2020, India's biggest fairness cream changed its name. Our advice didn't.",
  ["June-July 2020: HUL renamed Fair & Lovely as Glow & Lovely.","Re-hook: since 2014, ASCI rules bar ads showing darker skin as unsuccessful, yet 'this colour makes you look fair' is still everyday advice.","Payoff: a good colour isn't about lighter. It's about clearer, brighter, more even."],
  "Send to someone still choosing outfits to 'look fair'.","Has anyone told you a colour makes you look 'darker'?","Colour analysis","HUL press release (Jun 2020); Business Standard (2 Jul 2020); ASCI guidelines (2014)","Facts only. Don't mock the product or its users.")
t(22,4,'D4',"Your 'traditional' saree drape is about 150 years old.","It was a 19th-century makeover.",('stamp','1860s','Bombay'),'ms_hem',"Tradition had a stylist too.",
  "The way most Indian women drape a saree was a 19th-century makeover.",
  ["Historians credit Jnanadanandini Devi (of the Tagore family) with adapting a Parsi-Gujarati style in the 1860s-70s.","Re-hook: front pleats, a blouse, a petticoat: what we now call the Nivi drape went national. India still has dozens of drapes.","Payoff: drape and blouse cut change your lines more than the saree does."],
  "Send to your saree-obsessed friend.","Which drape does your family wear?","Body shape","ThePrint (book extract on Jnanadanandini Devi); MAP Academy","Say 'historians say'. Avoid the disputed breast-tax story.")
# ---- Wed 23 Dec
t(23,1,'L9',"Shein was banned in India in 2020. It's back.","What tests on its global products found.",('stamp','2020 → 2025','Case File'),'tia',"Case File #2. Let's look at the receipts.",
  "Shein was banned in India in 2020. In 2025 it came back, through Reliance.",
  ["Feb 2025: the 'Shein India' app launched, run by Reliance Retail with data kept in India.","Re-hook: Greenpeace tests on global Shein products: 7 of 47 broke EU chemical limits (2022); 18 of 56 in a 2025 follow-up. Shein disputes its critics.","Payoff: those were global products, not the India range. Whatever the brand: check fabric and reviews before you buy."],
  "Send to the friend with the Shein India app.","Would you buy from it?","Scan & Decide","TechCrunch (1 Feb 2025); Greenpeace (Nov 2022; Nov 2025 summary)","HIGH legal care: attribute every claim; say on screen 'global products, not the India range'.")
t(23,2,'C10',"Google needed 10 shades to 'see' skin.","Fashion still sorts everyone into 4 seasons.",('number','10','shades · Monk Scale 2022'),'ms_hem',"Four boxes for a billion faces?",
  "In 2022 Google admitted its skin scale wasn't seeing darker skin well, so it built a new one.",
  ["May 2022: Google released the 10-shade Monk Skin Tone Scale with Harvard sociologist Dr Ellis Monk.","Re-hook: the old Fitzpatrick scale (1975) was built for sunburn risk, not colour, and Indian skin alone spans types III to VI.","Payoff: four seasons can't describe a billion faces. You need a map built for yours."],
  "Send to your techie friend.","Which shade family are you closest to?","Colour analysis","Google blog (May 2022); IJDVL on Indian Fitzpatrick types","Monk shades aren't races; say so on screen.")
t(23,3,'D10',"'Fast fashion' was coined about Zara in 1989.","The term for your shopping habit is 37 years old.",('stamp','1989','New York'),'mr_markdown',"Fifteen days from sketch to store, sweetie.",
  "The phrase 'fast fashion' is only 37 years old.",
  ["A New York Times piece (31 Dec 1989) is widely credited with the term, describing Zara's New York store.","Re-hook: it described about 15 days from design to store. By 2021, reports said Shein added thousands of styles a day.","Payoff: speed sells; your wardrobe doesn't need it. Wait 24 hours before you buy."],
  "Send to your 'add to cart at 2 am' friend.","How fast do you buy after seeing a trend?","Scan & Decide","nss magazine on the NYT 1989 piece; Rest of World (2021)","Say 'widely credited'.")
t(23,4,'B3',"Ordering 3 sizes to return 2?","43% of Gen Z do it (US survey).",('number','43%','of Gen Z bracket'),'tia',"Guilty.",
  "Ordering S, M and L to send two back has a name: bracketing.",
  ["Tinuiti 2024 (US): 34% of shoppers bracket; among Gen Z, 43%.","Re-hook: we bracket because one brand's M is another's L. There's no common size standard most brands follow.","Payoff: measure chest, waist and hips once. Compare with each brand's chart before you order."],
  "Send to the friend who orders S, M and L.","Guilty or innocent?","Body shape · Scan & Decide","Tinuiti 2024 Apparel Marketing Study","US data; say so.",True)
# ---- Thu 24 Dec
t(24,1,'C11',"One photo made Europe swap 'pale is posh' for 'tan is rich'.","Beauty standards are just trends.",('stamp','1923','Cannes'),'ms_hem',"Standards change. Your colours don't need them.",
  "For centuries Europe prized pale skin. Then a photo of Coco Chanel flipped it.",
  ["Pale skin long signalled wealth in Europe: no outdoor labour.","Re-hook: Chanel was photographed tanned in 1923 and tans became chic. Historians say she amplified a shift already under way.","Payoff: Europe flipped its 'ideal' in a decade. Colours that suit you don't depend on any of it."],
  "Send to the friend who was told to 'stay out of the sun'.","Who told you to avoid the sun?","Colour analysis","History Today; The Irish Times","Add a sun-safety line. No fairness framing.")
t(24,2,'D9',"High heels were invented for men.","Persian soldiers on horseback.",('stamp','Persia','Cavalry'),'tia',"Wait, men wore them first?",
  "High heels were made for soldiers, not women.",
  ["Persian cavalry used heels to keep their feet in the stirrups (Bata Shoe Museum).","Re-hook: around 1600 Persian envoys brought them to Europe, where aristocratic men, Louis XIV included, wore them as status.","Payoff: by the 1800s heels were 'feminine'. Fashion's gender rules keep swapping."],
  "Send to the guy who mocks heels.","Would you wear heels?","Body shape","PBS; 99% Invisible, 'Feet of Engineering' (Elizabeth Semmelhack)","Say 'centuries ago'; dates vary.")
t(24,3,'L3',"'Vegan leather' is usually plastic.","Real leather has its own problems.",('vs','PU / PVC','Leather'),'mr_markdown',"Vegan sounds so kind, sweetie.",
  "Most 'vegan leather' is plastic. Here's the honest scorecard.",
  ["Most faux leather is PU or PVC, made from fossil fuels and not biodegradable.","Re-hook: tanning real leather uses harsh chemicals, and many 'plant leathers' still use PU binders.","Payoff: there's no perfect option. Buy the one you'll wear for years."],
  "Send to your vegan friend.","Which would you pick?","Fabric library","Earth.org; CFSD vegan leather review (2023)","A genuine two-sides piece.",True)
t(24,4,'B4',"India makes 8.5% of the world's textile waste.","About 7.8 million tonnes a year.",('number','7.8M t','textile waste a year'),'tia',"That's… a lot of clothes.",
  "India throws away almost 8 million tonnes of textiles a year.",
  ["Fashion for Good (2022): about 7,793 kilotonnes a year, 8.5% of the global total.","Re-hook: that includes factory offcuts of clothes we never even buy. Panipat and Tiruppur handle much of it.","Payoff: the greenest garment is the one you wear 30 times. Ask: will I wear it 30 times?"],
  "Send to the friend doing a cupboard clear-out.","What do you do with clothes you don't wear?","Scan & Decide","Fashion for Good, 'Wealth in Waste' (Jul 2022)","Say 'textile waste', not 'clothes we throw out'.")
# ---- Fri 25 Dec
t(25,1,'C12',"Pink used to be for boys.","A 1918 trade magazine called it 'stronger'.",('stamp','1918','Pink = boys'),'tia',"Who decided pink is for girls?",
  "In 1918, a magazine recommended pink for boys.",
  ["June 1918, Earnshaw's Infants' Department: pink for boys, blue for girls.","Re-hook: historian Jo Paoletti says the colour coding settled only around the 1940s or later. 'Pink is for girls' is younger than your grandparents.","Payoff: colour has no gender. Your undertone decides your pink: rose, coral or fuchsia."],
  "Send to the guy who refuses to wear pink.","Guys: would you wear pink?","Colour analysis (men)","Live Science; Smithsonian via The Society Pages (Paoletti)","Not every family followed it; say so.")
t(25,2,'D11',"Women's pockets once held two live ducks.","Then fashion took them away.",('stamp','1700s','Tie-on pockets'),'ms_hem',"Fake pockets are a design choice.",
  "Women's pockets used to be big enough to steal two live ducks.",
  ["From about 1650 to the late 1800s, women wore separate tie-on pockets under their skirts (V&A).","Re-hook: a thief, Jane Griffiths, made off with a neighbour's two live ducks (V&A). As women's silhouettes changed, tie-on pockets fell out of favour.","Payoff: check for real pockets before you buy. Fake pockets are a choice someone made."],
  "Send to every girl whose jeans have fake pockets.","Real pockets: dealbreaker?","Scan & Decide · Style a piece","V&A, 'Women's tie pockets'","")
t(25,3,'B6',"Stop washing your jeans after every wear.","One pair uses 3,781 litres of water in its life.",('number','3,781 L','per pair of jeans'),'tia',"I wash mine every time…",
  "One pair of jeans uses 3,781 litres of water over its life.",
  ["Levi's 2015 life-cycle study of the 501: 3,781 L of water and 33.4 kg CO2e per pair; 68% of the water is growing the cotton, and washing is the part you control.","Re-hook: the freezer trick? Levi's own CEO reportedly called it an old wives' tale.","Payoff: spot-clean, air out, and wash cold and inside out only when needed."],
  "Send to the friend who washes jeans after one wear.","How many wears before you wash yours?","Fabric care · Fabric library","Levi Strauss & Co. LCA (17 Mar 2015)","",True)
t(25,4,'D12',"Polyester is younger than your grandmother.","Invented in 1941, in a Lancashire lab.",('stamp','1941','Lancashire'),'ms_hem',"Same plastic family as your water bottle.",
  "Polyester was invented in 1941.",
  ["John Whinfield and James Dickson at the Calico Printers' Association made PET fibre in 1941.","Re-hook: wartime secrecy kept it quiet; Terylene and Dacron launched around 1951. It's the same PET family as water bottles.","Payoff: read the label. In humid Indian weather, check breathability before you buy."],
  "Send to the friend who never reads labels.","Check one label now: what does it say?","Fabric library","Science Museum Group; 'John Rex Whinfield' (Wikipedia)","Don't repeat the polyester-share stat (Ep3 covered it).")
# ---- Sat 26 Dec
t(26,1,'D6',"A man went to jail over a play about the blue in your jeans.","Bengal, 1861.",('stamp','1859-61','Bengal'),'ms_hem',"Indigo has a history.",
  "In 1861 a man went to jail for publishing a play about indigo.",
  ["1859-60: Bengal farmers refused to grow indigo under planters' coercive contracts.","Re-hook: Dinabandhu Mitra's play Nil Darpan exposed it. Rev. James Long, who published the English translation, was jailed for a month and fined ₹1,000; Kaliprasanna Singha paid the fine on the spot.","Payoff: next time you wear blue, remember who grew it."],
  "Send to the friend who owns 12 pairs of jeans.","How many jeans do you own?","Colour combo","Banglapedia, 'Long, Rev. James' and 'Indigo Resistance Movement'; ThePrint (indigo history); 'Indigo revolt' (Wikipedia)","Don't claim today's denim uses Bengal indigo. Sources disagree on the translator; don't name one.")
t(26,2,'S3',"'Round face = square frames' has no study behind it.","We looked.",('vs','Face shape','Fit + colour'),'tia',"So the rule is just… a rule?",
  "The most repeated glasses rule has no peer-reviewed study behind it.",
  ["We found no peer-reviewed study proving 'choose frames opposite to your face shape'.","Re-hook: research shows frames change how people read you; rimless glasses raised perceived trustworthiness (2011).","Payoff: start with face shape, then judge bridge fit, scale and colour against your skin."],
  "Send to the friend trying frames for a month.","Show us your favourite frames.","Face shape","Leder et al. (2011), Swiss Journal of Psychology","Be honest: our recommendations are guidance, not proven science.")
t(26,3,'L8',"79% of green ad claims checked in India were misleading or exaggerated.","There are rules now. Here's how to spot it.",('number','79%','of claims checked (ASCI)'),'mr_markdown',"Eco! Green! Conscious!",
  "India's ad watchdog checked green claims. 79% didn't hold up.",
  ["ASCI's green-claims guidelines took effect in Feb 2024; its study found 79% of checked claims exaggerated or misleading.","Re-hook: the CCPA's Oct 2024 guidelines say 'green', 'eco' and 'sustainable' need evidence, and endorsers share responsibility.","Payoff: ask three things: what exactly, how much, and who verified it?"],
  "Send to anyone who trusts 'eco' tags.","Drop an eco claim you've seen and we'll decode it.","Scan & Decide","Mongabay India (May 2024); KPMG on the CCPA guidelines (Dec 2024)","Don't accuse Indian brands; show the checklist. HOLD (26 Dec): 79% seen only second-hand (Mongabay quoting a lawyer; no sample size, no mention of fashion). Open the ASCI study before building.",True)
t(26,4,'B7',"Why it looks different when it arrives.","Colour is the #2 reason clothes go back.",('swatch','On screen','In your room'),'tia',"I ordered coral. I got… salmon?",
  "You ordered coral and got salmon. Here's why.",
  ["In a Coresight survey (US), colour was behind 16% of apparel returns.","Re-hook: phone screens, studio lights and editing can shift colour. And even the right colour can be wrong for your undertone.","Payoff: check customer photos taken in daylight, and know your colours before you buy."],
  "Send to the friend whose orders never match the photo.","What's your worst 'expectation vs reality' order?","Colour analysis · Scan & Decide","Coresight Research","Label it as a US survey.")
# ---- Sun 27 Dec
t(27,1,'C7',"Since 2014, an Indian ad can't show dark skin losing a job.","Our mums grew up without that rule.",('stamp','2014','ASCI'),'ms_hem',"The advice we absorbed came from ads.",
  "Since 2014, Indian ads have had rules about skin colour.",
  ["Aug 2014: ASCI issued guidelines for skin-lightening ads.","Re-hook: ads can't show darker skin as unattractive or unsuccessful in marriage, jobs or promotion, or link skin tone to caste or community.","Payoff: regulators judged those ads harmful. The 'rules' we grew up with were marketing."],
  "Send to your mum.","Which old ad do you still remember?","Colour analysis","afaqs (2014); exchange4media (2014)","No ad clips showing distress.")
t(27,2,'D7',"A fabric went extinct. Scientists brought it back from a dried leaf.","Dhaka muslin: 'woven air'.",('stamp','Kew','London'),'tia',"Wait, fabrics can go extinct?",
  "A fabric so fine it was called 'woven air' went extinct.",
  ["Mughal-era Dhaka muslin came from phuti karpas cotton grown only near Dhaka; the craft died out in the 1800s.","Re-hook: around 2014 Bangladesh began a revival, using a herbarium sample at Kew to identify the plant and retraining jamdani weavers.","Payoff: handloom isn't nostalgia. It's knowledge we can lose."],
  "Send to the friend who loves handloom.","Which Indian fabric should never disappear?","Fabric library","Smithsonian Magazine; Al Jazeera (9 Mar 2022)","Skip the contested 'weavers' thumbs' legend.",True)
t(27,3,'L4',"20,000 tonnes of 'organic' cotton weren't organic.","One investigation, 2020.",('number','20,000 t','wrongly certified'),'mr_markdown',"Organic! Says so on the tag!",
  "One investigation found 20,000 tonnes of fake organic cotton.",
  ["GOTS (2020) found about 20,000 tonnes falsely certified as organic in India, with forged certificates; it banned 11 companies.","Re-hook: a consultant quoted by the NYT (2022) estimated half to four-fifths of Indian organic cotton may not be genuine. Textile Exchange disputes the scale, and honest farmers are victims too.","Payoff: look for a certificate number you can check in the GOTS database."],
  "Send to the friend who pays extra for 'organic'.","Do you check certificates?","Fabric library","GOTS press release (2020); NYT (Feb 2022) via NZ Herald","Attribute the estimate to the consultant, not the NYT.")
t(27,4,'C8',"In Seoul, one hour of colour draping costs up to 180,000 won.","Roughly ₹10,000+, booked weeks ahead.",('number','₩180K','per hour (2026 guides)'),'tia',"And it was built for East Asian skin.",
  "In Seoul, people pay up to 180,000 won for one hour of colour analysis.",
  ["Seoul personal-colour sessions run about KRW 80,000-180,000 (2026 guides); K-pop stars filmed theirs.","Re-hook: the Korean system was refined on East Asian skin, not ours.","Payoff: you deserve a map built for Indian skin."],
  "Send to the friend planning a Seoul trip.","Would you pay ₹10,000 for this?","Colour analysis","Hani Seoul guide (2026); Korea Experience (2026)","Check the day's ₹ rate before posting. Don't attack competitors.")
# ---- Mon 28 Dec
t(28,1,'D5',"India's freedom fight once happened in our wardrobes.","31 July 1921: a bonfire of foreign cloth.",('stamp','31 July 1921','Bombay'),'ms_hem',"Clothes were never 'just clothes'.",
  "On 31 July 1921, Gandhi set foreign cloth on fire in Bombay.",
  ["The bonfire at Elphinstone Mill, Parel, drew thousands and launched a boycott of foreign cloth.","Re-hook: khadi became a statement of self-reliance, not fashion.","Payoff: what you wear has always been a choice with a story."],
  "Send to the friend who says clothes are 'just clothes'.","Do you own any khadi?","Fabric library (khadi)","The Wire; mkgandhi.org chronology","Political: stay factual, no modern parties.")
t(28,2,'L5',"Viscose, modal, lyocell: same trees, very different factories.","Know which one you're wearing.",('vs','Viscose','Lyocell'),'mr_markdown',"It's from trees, so it's natural, sweetie!",
  "Viscose, modal and lyocell all start as wood. They don't end the same way.",
  ["All three are made from wood pulp; by Canopy's estimate, hundreds of millions of trees a year go into fabric.","Re-hook: campaigners (Changing Markets, 2017-18) alleged polluting viscose plants; lyocell (e.g. Tencel) uses a closed-loop solvent process.","Payoff: same softness, very different footprint. Read the label."],
  "Send to the friend who thinks viscose is 'natural'.","Which one's in your wardrobe right now?","Fabric library","Canopy (CanopyStyle); Changing Markets 'Dirty Fashion'","Don't name individual plants.",True)
t(28,3,'B5',"15 million garments a week arrive at one market in Ghana.","Where 'donated' clothes can end up.",('number','15M','garments a week'),'tia',"I thought donating solved it…",
  "Every week, about 15 million second-hand garments arrive at one market in Ghana.",
  ["Kantamanto market, Accra: about 15 million garments a week (AFP, 2024).","Re-hook: part of each bale is unsellable and gets dumped; in Chile's Atacama desert, tens of thousands of tonnes have piled up. The trade also feeds thousands of livelihoods.","Payoff: donating isn't the end of the story. Buying less is."],
  "Send to the friend who thinks donating solves it.","Did you know this?","Scan & Decide","AFP via phys.org (Feb 2024); Al Jazeera (Nov 2021)","Say 'tens of thousands of tonnes'; give both sides.")
t(28,4,'S4',"Same height, same weight, different size.","Why one 'M' never fits like another.",('vs','Brand A: M','Brand B: M'),'tia',"I'm three sizes at once!",
  "You're an M here, an L there and an S somewhere else. Here's why.",
  ["Brands cut to their own fit models; most don't follow a common size standard.","Re-hook: India even launched a national body-sizing survey (INDIAsize, NIFT) to build its own chart.","Payoff: measure chest, waist and hips once, and check each brand's chart."],
  "Send to the friend who's three sizes at once.","What's your most confusing size?","Body shape","NIFT INDIAsize (verify status before posting)","Verify the INDIAsize details first.")
# ---- Tue 29 Dec
t(29,1,'D13',"The man who invented jeans wasn't Levi.","Jacob Davis, a tailor in Reno.",('stamp','Patent','20 May 1873'),'ms_hem',"The tailor stayed a footnote.",
  "The man who invented jeans wasn't Levi Strauss.",
  ["A customer kept tearing his pockets, so tailor Jacob Davis added copper rivets.","Re-hook: he couldn't afford the patent; his cloth supplier, Levi Strauss, paid. US Patent 139,121 came on 20 May 1873.","Payoff: the name sold the jeans. The fit is what makes them work."],
  "Send to your denim-head friend.","What's your forever jeans brand?","Body shape","Google Patents US139121; US National Archives blog","")
t(29,2,'L7',"Why your polyester gym tee smells worse than cotton.","One bacterium shows up almost only on polyester.",('vs','Polyester','Cotton'),'tia',"So it's not me, it's the shirt?",
  "Your gym tee smells worse than your cotton one, and scientists know why.",
  ["A 2014 study tested 26 people's shirts after a spin class; a trained panel rated the polyester ones as smelling worse.","Re-hook: Micrococcus bacteria were found almost only on the synthetic shirts. Polyester still dries fast, so it isn't useless.","Payoff: for humid Indian days, choose cotton or blends, and wash synthetics soon after sweating."],
  "Send to your gym buddy.","Team cotton or team dri-fit?","Fabric library","Callewaert et al., Applied and Environmental Microbiology (2014)","A small study; say so.")
t(29,3,'C4',"There is no such thing as 'Indian skin tone'.","Six North Indian communities alone showed a 3x range in melanin.",('number','3x','range in melanin'),'ms_hem',"We're not one shade.",
  "There's no such thing as one 'Indian skin tone', and science shows it.",
  ["Dabas et al. (2023): 574 adults from six North Indian populations; melanin index from 17.93 to 56.92.","Re-hook: dermatologists place Indians across Fitzpatrick types III to VI, and every depth has warm, cool and neutral undertones.","Payoff: 'Indian skin' isn't one palette. Yours is your own."],
  "Send to your family group: we're not one shade.","Warm, cool or no idea?","Colour analysis","Indian Dermatology Online Journal (2023, PMC10231713); IJDVL","Never rank regions, castes or communities.",True)
t(29,4,'L11',"Since July 2026, big EU brands can't destroy unsold clothes.","India has no such rule yet.",('stamp','19 July 2026','EU'),'mr_markdown',"No more bonfires in Europe, sweetie.",
  "Europe just made it illegal for big brands to destroy unsold clothes.",
  ["European Commission: the ban applies to large companies from 19 July 2026 and to medium-sized ones in 2030.","Re-hook: the Commission estimates 4-9% of unsold textiles in Europe were destroyed before ever being worn.","Payoff: India has no equivalent rule. Should it?"],
  "Send to your policy-nerd friend.","Should India ban it?","Brand purpose","European Commission (17 Jul 2026)","Exceptions cover damaged, unsafe and counterfeit goods.")
# ---- Wed 30 Dec
t(30,1,'D14',"No, women didn't remove ribs for corsets.","But what's true is stranger.",('stamp','MYTH','Corsets'),'tia',"So the rib story is fake?",
  "The famous 'ribs removed for corsets' story is a myth.",
  ["Historian Valerie Steele found no evidence the surgery ever happened.","Re-hook: surviving corsets rarely measure under about 20 inches, but corsets did reshape rib cages over years of wear.","Payoff: today's waist trainers sell the same promise. Dress the shape you have."],
  "Send to the friend buying a waist trainer.","Have you tried shapewear?","Body shape","Collectors Weekly; Valerie Steele, The Corset (Yale UP, 2001)","Body image: no weight talk.")
t(30,2,'L12',"In 2011 a court shut 700+ dyeing units in one go.","Tiruppur, India's T-shirt capital.",('number','700+','units shut, 2011'),'ms_hem',"Your tee's colour has a river behind it.",
  "In 2011, one court order shut more than 700 dyeing units in Tiruppur.",
  ["1996: farmers petitioned over the polluted Noyyal river.","Re-hook: in 2011 the Madras High Court ordered 700+ dyeing and bleaching units closed. Units now claim zero liquid discharge, but reports said the river was still polluted.","Payoff: the colour of your tee has a river behind it."],
  "Send to anyone from Tamil Nadu.","Should the brands that buy from them pay too?","Fabric library","Down to Earth (2011; later report)","Court record; don't name units.")
t(30,3,'L13',"296 tanneries were shut so Kumbh water would be clean.","Kanpur, 2018.",('number','296','tanneries shut'),'tia',"Both sides here are real.",
  "In 2018, Uttar Pradesh shut 296 tanneries for the Kumbh.",
  ["Nov 2018: UP ordered Kanpur-area tanneries shut from 15 Dec to 15 Mar after a National Green Tribunal report.","Re-hook: reports said about 1.5 crore litres a day of chromium-laced effluent reached the river, while owners reported huge losses and lakhs of jobs at risk.","Payoff: leather you keep for 10 years beats leather you replace every year."],
  "Send to the friend buying a leather jacket.","Who should pay for the clean-up?","Fabric library","Hindustan Times (22 Nov 2018); Down to Earth","Don't name tanneries; show the workers' side too.")
t(30,4,'L10',"The cotton in your clothes may be linked to deforestation in Brazil.","A 2024 investigation alleged it.",('number','816,000 t','cotton traced'),'mr_markdown',"Better Cotton! It's in the name!",
  "A 2024 investigation traced 816,000 tonnes of cotton from Brazil to big fashion brands.",
  ["Earthsight's 'Fashion Crimes' (Apr 2024) traced cotton from two Brazilian producers to Asian factories supplying H&M and Inditex (Zara).","Re-hook: it alleged links to illegal deforestation and land-grabbing. H&M called the findings 'highly concerning'; Better Cotton said it would investigate.","Payoff: ask brands for traceable cotton."],
  "Send to the friend who loves Zara.","Do labels like 'Better Cotton' mean anything to you?","Fabric library","Earthsight, Fashion Crimes (Apr 2024)","HIGH legal care: always 'Earthsight alleged'. Check Better Cotton's outcome before posting.",True)

# ---- Street-survey format (Divya's reference, 18 Dec): Tia with a clipboard outside a mall, quick Q&A, expressions change on
# every line, word-by-word captions, a twist at the end. One per day. (question Tia asks, the shopper's confident first answer, the twist)
SURVEY = {
 '19-1': ("Excuse me! Do you know your colour season?", "Deep Winter! A filter told me.", "Tia: 'And the filter knew your undertone how?' Shopper's smile freezes."),
 '20-2': ("Quick survey: warm or cool undertone?", "Warm. Same as my sister.", "Her sister walks up in the exact same top: one glows, one looks tired. Both stare."),
 '21-3': ("How many clothes did you buy today?", "Only six! I had nothing to wear.", "Tia: 'What's in the bag from last week?' Shopper: '...the same six, but in blue.'"),
 '22-2': ("Why don't you wear linen?", "It creases. I like wrinkle-free.", "Tia reads his 'wrinkle-free' shirt label: 100% polyester, and he's sweating. Long pause."),
 '23-4': ("Do you ever order 3 sizes?", "Never! Okay, sometimes. Okay, always.", "Delivery guy walks past with 3 identical parcels: 'Ma'am, your S, M and L.'"),
 '24-3': ("Is your bag real leather?", "Vegan leather! Saving the planet.", "Tia flips the tag: 'PU: polyurethane.' 'Is that… a plant?' 'It's plastic.'"),
 '25-1': ("Sir, would you wear pink?", "Pink? I'm a man!", "Tia: 'In 1918 pink was for boys.' He looks down at his daughter's pink bag he's carrying. Shrugs. 'Fine. Coral.'"),
 '26-4': ("Did your last order look like the photo?", "Exactly like it!", "She pulls it out: the 'coral' top is salmon. Friend: 'You said coral.' Silence."),
 '27-3': ("Is your T-shirt organic?", "Of course. I paid extra.", "Tia: 'Certificate number?' Shopper: '...it had a leaf on the tag.'"),
 '28-4': ("What size are you?", "M. Always M.", "Tia: 'Which brand?' 'M here, L there, S in that one… I'm three sizes.'"),
 '29-2': ("Why does your gym tee smell?", "Because I work out hard!", "Tia: 'It's the polyester. There's a study.' He sniffs his cotton tee. Silence."),
}
for x in T:
    x['format'] = 'Street survey' if x['id'] in SURVEY else 'Explainer'
    if x['id'] in SURVEY: x['survey'] = SURVEY[x['id']]
