import json,glob,sys
C={}
for f in glob.glob(sys.argv[1]+'/d?.json'):C.update(json.load(open(f)))
for k in C:C[k].pop('P',None) if False else None
open('cels_all.js','w').write('const EXPO='+json.dumps(json.load(open('exposure.json')))+',CELS='+json.dumps(C,separators=(',',':')));print(len(C),'whole drawings')
