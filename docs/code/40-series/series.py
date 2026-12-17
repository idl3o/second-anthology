"""Paper 40: where each paper's headline result binds, which principle carries it,
a recoding test, and a consistency check on figures shared between papers.
Codes are the author's judgement from each paper's abstract and synthesis (see paper 40, Table 1)."""
import itertools, collections
# n: (location, alternative or None, principle)
# I = inside the protocol (consensus, code, on-chain mechanism)
# B = boundary between ledger and world (custodians, issuers, oracles, bridges, keys, attestations)
# O = outside (law, demand, institutions, people, physics)
C = {
 1:("O",None,"P1"), 2:("I",None,"P2"), 3:("B",None,"P2"), 4:("B",None,"P5"), 5:("O",None,"P7"),
 6:("B",None,"P2"), 7:("I","B","P4"), 8:("I","O","P2"), 9:("O",None,"P7"), 10:("I","B","P6"),
 11:("I","O","P4"), 12:("I","B","P4"), 13:("B",None,"P3"), 14:("O","I","P4"), 15:("B",None,"P2"),
 16:("I",None,"P3"), 17:("I","B","P2"), 18:("B",None,"P2"), 19:("O","I","P7"), 20:("B","I","P3"),
 21:("O","I","P4"), 22:("O",None,"P7"), 23:("O","I","P5"), 24:("O","I","P6"), 25:("O","I","P7"),
 26:("B",None,"P7"), 27:("B",None,"P3"), 28:("B","O","P4"), 29:("O","B","P7"), 30:("B",None,"P3"),
 31:("B","I","P2"), 32:("B",None,"P7"), 33:("O","B","P2"), 34:("B","O","P5"), 35:("O",None,"P2"),
 36:("O","I","P4"), 37:("B","I","P3"), 38:("O","B","P2"), 39:("O",None,"P7"),
}
assert len(C)==39
base = collections.Counter(v[0] for v in C.values())
print("Headline location as coded:", dict(base), " inside share %.1f%%" % (100*base["I"]/39))
bord = [n for n,v in C.items() if v[1]]
print("Borderline codes:", len(bord), bord)
res = collections.Counter(); ins=[]
for combo in itertools.product([0,1], repeat=len(bord)):
    loc = {n:v[0] for n,v in C.items()}
    for n,b in zip(bord,combo):
        if b: loc[n]=C[n][1]
    k = sum(1 for x in loc.values() if x=="I"); ins.append(k)
print("Recodings:", len(ins), " inside count min %d max %d median %d" % (min(ins),max(ins),sorted(ins)[len(ins)//2]))
print("  inside share range %.0f%%-%.0f%%; share of recodings with inside >= half: %.4f" %
      (100*min(ins)/39, 100*max(ins)/39, sum(1 for k in ins if k>=19.5)/len(ins)))
print("  boundary-or-outside share range %.0f%%-%.0f%%" % (100*(39-max(ins))/39, 100*(39-min(ins))/39))
# boundary alone
bs=[]
for combo in itertools.product([0,1], repeat=len(bord)):
    loc = {n:v[0] for n,v in C.items()}
    for n,b in zip(bord,combo):
        if b: loc[n]=C[n][1]
    bs.append(sum(1 for x in loc.values() if x=="B"))
print("  boundary count as coded %d, range %d-%d" % (base["B"],min(bs),max(bs)))
pc = collections.Counter(v[2] for v in C.values())
print("Principle carrying the headline result:", dict(sorted(pc.items())))
by_part = {"I":range(1,5),"II":range(5,10),"III":range(10,15),"IV":range(15,21),"V":range(21,30),"VI":range(30,40)}
for p,r in by_part.items():
    c=collections.Counter(C[n][0] for n in r); print(f"  Part {p:3s}", dict(c))
# consistency of figures shared between papers
print("\nShared-figure checks:")
chk = [
 ("BTC security flow: $0.91m/h (paper 2) x 8,760 h vs $8.0bn/yr (paper 3)", 0.91e6*8760/1e9, 8.0),
 ("ETH bond: 44.19m ETH /3 x $1,466 (papers 2,3,25) vs $21.6bn", 44.19e6/3*1466/1e9, 21.6),
 ("BTC value $970bn (paper 2, 7 Dec) / 20.12m coins vs $47.3k (paper 31, 9 Dec), $k", 970e9/20.12e6/1e3, 47.3),
 ("Kelp rsETH loss $m (papers 18 and 20)", 292, 292),
 ("USDC March 2023 low, cents (papers 5, 6, 7)", 86, 86),
]
for name,a,b in chk:
    print(f"  {name}: {a:.2f} vs {b:.2f}  diff {100*(a-b)/b:+.1f}%")
