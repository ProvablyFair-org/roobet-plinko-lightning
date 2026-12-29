"""Independent arithmetic for the default game hash published on the Roobet Plinko verifier.
Public calculator linked from https://roobet.com/fair > Plinko > Verify Results
Source identifier plinko-kkqkvy, file src/index.js.
Run with Python 3, no private data or network required. Models all 27 standard tables and the supplied 16-row Lightning example.
"""
import hashlib,hmac,math,struct
from collections import Counter,defaultdict
from fractions import Fraction
EXAMPLE='798db1bf2b5b833345b693e0e978ed4d455ebd304c7e9a822fe5686c942cddf6'
COUNT=65536
# Symmetric payouts, left edge through centre, in hundredths of stake.
STD={'Low':[1600,900,200,140,140,120,110,100,50],
     'Medium':[11000,4100,1000,500,300,150,100,50,30],
     'High':[100000,13000,2600,900,400,200,20,20,20]}
def both(s):
    return s+s[-2::-1]
# Additional public tables. Columns run from the left edge to the middle, in tenths.
short={
'Low':[[56,21,11,10,5],[56,20,16,10,7],[89,30,14,11,10,5],[84,30,19,13,10,7],
       [100,30,16,14,11,10,5],[81,40,30,19,12,9,7],[71,40,19,14,13,11,10,5],[150,80,30,20,15,11,10,7]],
'Medium':[[130,30,13,7,4],[180,40,17,9,5],[220,50,20,14,6,4],[240,60,30,18,7,5],
       [330,110,40,20,11,6,3],[430,130,60,30,13,7,4],[580,150,70,40,19,10,5,2],[880,180,110,50,30,13,5,3]],
'High':[[290,40,15,3,2],[430,70,20,6,2],[760,100,30,9,3,2],[1200,140,52,14,4,2],
       [1700,240,81,20,7,2,2],[2600,370,110,40,10,2,2],[4200,560,180,50,19,3,2,2],[6200,830,270,80,30,5,2,2]]
}
def tables():
    for name,rows in short.items():
        for n,h in enumerate(rows,8):
            vals=h+h[::-1] if n%2 else both(h)
            assert len(vals)==n+1
            yield name,n,[10*x for x in vals]
        yield name,16,both(STD[name])
ways=[math.comb(16,i) for i in range(17)]
def shuffled(xs,stream):
    a=list(xs)
    for n in range(len(a),1,-1):
        partner=int(n*next(stream))
        a[n-1],a[partner]=a[partner],a[n-1]
    return a
def board(gh):
    stream=(u/2**32 for i in range(13) for u in struct.unpack('>8I',hmac.digest(str(i).encode(),gh.encode(),'sha256')))
    draws=iter(v/100 for v in shuffled(range(100),stream))
    # The official generator consumes draws for proposed zero slots, then replaces these with slots 6,8,10.
    count=2+int(2*next(draws))
    used=set()
    while len(used)<count:
        used.add(6+int(5*next(draws)))
    next(draws)
    values=[2,5,5,7,7,8,8,9,9,10,10,12,12,20,25,30,35,40,50]
    bonus=shuffled(values,iter([next(draws) for _ in values]))
    pegs={}
    while len(pegs)<3:
        r=4+int(11*next(draws))
        c=1+int((r-1)*next(draws))
        if all(abs(r-x)+abs(c-y)>=4 for x,y in pegs):
            pegs[r,c]=bonus[len(pegs)]
    return pegs
def adjust(vals,idx,target,excluded,wt):
    # Share the change of expected value across the remaining eligible holes.
    changed=(vals[idx]-target)*wt[idx]
    vals[idx]=target
    recipients=set(range(17))-set(excluded)-{idx}
    for j in recipients:
        vals[j]+=changed/(len(recipients)*wt[j])
def slots(weight):
    values=[Fraction(v*96,9900) for v in both(STD['High'])]
    exclude=set()
    for k in [6,8,10]:
        adjust(values,k,Fraction(0),exclude,ways)
        exclude.add(k)
    for k in range(17):
        if values[k]>1000:
            adjust(values,k,Fraction(1000),exclude,ways)
            exclude.add(k)
    for k in range(17):
        values[k]*=Fraction(ways[k],weight[k])
    exclude={i for i,x in enumerate(values) if x>=1000 or x<=Fraction(1,100) or (x*100).denominator==1}
    for i in range(17):
        if i not in exclude:
            target=Fraction(math.floor(100*values[i]+Fraction(1,2)),100)
            adjust(values,i,target,exclude,weight)
            exclude.add(i)
    return values
def paths(pegs):
    # Enumerate bitstrings. Each bit that points right adds one to the column.
    hit=Counter()
    for n in range(COUNT):
        bonus=sum(b for (r,c),b in pegs.items() if bin(n & ((1<<r)-1)).count('1')==c)
        hit[bin(n).count('1'),max(bonus,1)]+=1
    return hit
def check_paths(pegs):
    # Independent count using a left-to-right recurrence through the board.
    states={(0,0):1}
    for r in range(1,17):
        nextstates=defaultdict(int)
        for (c,m),n in states.items():
            for nc in (c,c+1):
                nextstates[nc,m+pegs.get((r,nc),0)]+=n
        states=nextstates
    hit=Counter()
    for (c,m),n in states.items():
        hit[c,max(m,1)]+=n
    return hit
if __name__=='__main__':
    print('Standard modes, rows, % returned')
    for name,n,values in tables():
        print(name,n,sum(math.comb(n,i)*k for i,k in enumerate(values))/2**n)
    pegs=board(EXAMPLE)
    print('Example peg (row,column) -> multiplier',pegs)
    hits=paths(pegs)
    assert hits==check_paths(pegs) and sum(hits.values())==COUNT
    weight=[sum(m*n for (hole,m),n in hits.items() if hole==i) for i in range(17)]
    payouts=slots(weight)
    print('Bottom slots', [float(x) for x in payouts])
    total=sum(payouts[c]*m*k for (c,m),k in hits.items())
    print('Sum of gross returns in units of stake',float(total))
    pct=100*total/COUNT
    print('Lightning example, % returned',float(pct),'% edge',float(100-pct))
    print('Zero-payout paths',sum(k for (c,m),k in hits.items() if not payouts[c]))
    assert abs(pct-96)<=Fraction(1,2)
