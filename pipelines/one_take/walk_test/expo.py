import json,numpy as np
M=json.load(open('motion.json'));h=np.array(M['Q']['Head']);y=np.degrees(np.unwrap(np.arctan2(h[:,0,2],h[:,2,2])));v=np.abs(np.gradient(y));f=np.convolve(v>7,np.ones(3),'same')>0
E=[i if f[i] else i-i%2 for i in range(len(y))];json.dump(E,open('exposure.json','w'));print(','.join(map(str,sorted(set(E)))))
