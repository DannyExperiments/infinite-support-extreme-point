"""Finite rational replay of active weights and homogeneous ranks."""
from fractions import Fraction as F
from itertools import combinations

def rank(rows):
    rows=[list(map(F,r)) for r in rows]
    ans=0
    for j in range(len(rows[0])):
        pivot=next((i for i in range(ans,len(rows)) if rows[i][j]),None)
        if pivot is None: continue
        rows[ans],rows[pivot]=rows[pivot],rows[ans]
        p=rows[ans][j]
        for i in range(ans+1,len(rows)):
            if rows[i][j]:
                f=rows[i][j]/p
                rows[i]=[v-f*w for v,w in zip(rows[i],rows[ans])]
        ans+=1
    return ans

N=24
x=[F(1,2**(i+1)) for i in range(N) for _ in range(3)]
rows=[]
for i in range(N):
    for pair in combinations(range(3*i,3*i+3),2):
        s=set(range(0,3*i,3))|set(pair)
        assert sum(x[j] for j in s)==1
        rows.append([int(j in s) for j in range(3*N)])
assert rank(rows)==3*N
print(f"{len(rows)} exact active sums; rational constraint rank {3*N}.")
