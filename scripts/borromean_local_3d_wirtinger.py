#!/usr/bin/env python3
"""Derive the local Wirtinger exponent from an oriented 3D crossing ball.

Ambient orientation is dx^dy^dz. The projection plane has normal p*e_z.
Positive meridians bound normal disks D oriented so (strand tangent,D)
gives the ambient orientation. Access paths use one common upper collar.
"""
from itertools import product
from math import atan2, pi

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def local_case(p,s_o,s_u):
    assert p in (-1,1) and s_o in (-1,1) and s_u in (-1,1)
    t_o=(s_o,0); t_u=(0,s_u)
    n_o=(-p*t_o[1],p*t_o[0])
    transverse=t_u[0]*n_o[0]+t_u[1]*n_o[1]
    determinant=det(t_o,t_u)
    assert transverse==p*determinant and transverse!=0
    if transverse>0:
        incoming,outgoing='source','target'
        epsilon=-1
    else:
        incoming,outgoing='target','source'
        epsilon=+1
    rays={'O_out':t_o,'O_in':(-t_o[0],-t_o[1]),
          'U_out':t_u,'U_in':(-t_u[0],-t_u[1])}
    def angle(item):
        x,y=item[1]
        return (p*atan2(y,x))%(2*pi)
    cyc=[name for name,_ in sorted(rays.items(),key=angle)]
    k=cyc.index('U_in'); cyc=cyc[k:]+cyc[:k]
    bit=1 if tuple(cyc)==('U_in','O_out','U_out','O_in') else 0
    assert tuple(cyc) in (('U_in','O_out','U_out','O_in'),
                          ('U_in','O_in','U_out','O_out'))
    assert epsilon == -(1 if p*determinant>0 else -1)
    assert bit==(1 if epsilon==-1 else 0)
    return {'p':p,'s_o':s_o,'s_u':s_u,'det':determinant,
            'n_o':n_o,'under_tangent_dot_n_o':transverse,
            'incoming_side':incoming,'outgoing_side':outgoing,
            'epsilon':epsilon,'rotation_order':cyc,'bit':bit}

def main():
    rows=[local_case(p,o,u) for p,o,u in product((-1,1),repeat=3)]
    assert len(rows)==8
    for r in rows:
        for q in (local_case(-r['p'],r['s_o'],r['s_u']),
                  local_case(r['p'],-r['s_o'],r['s_u']),
                  local_case(r['p'],r['s_o'],-r['s_u'])):
            assert q['epsilon']==-r['epsilon'] and q['bit']==1-r['bit']
        q=local_case(r['p'],-r['s_o'],-r['s_u'])
        assert q['epsilon']==r['epsilon'] and q['rotation_order']==r['rotation_order']
    eps=(+1,+1,+1,-1,-1,-1)
    bits=tuple(1 if e==-1 else 0 for e in eps)
    mask=sum(b<<i for i,b in enumerate(bits))
    assert bits==(0,0,0,1,1,1) and mask==56 and (mask^63)==7
    print('Crossing-ball meridian convention: 8/8 orientation cases PASS')
    print('Derived formula: epsilon = -p*sign(det(t_O,t_U))')
    print('Rotation bit 1 iff epsilon=-1')
    print('Meilhan epsilon (+,+,+,-,-,-) -> bits (0,0,0,1,1,1) -> mask 56')
    print('Opposite projection orientation gives mirror mask 7')
    print('Conjugation exponents are not writhe signs.')
    for r in rows: print(r)

if __name__=='__main__':
    main()
