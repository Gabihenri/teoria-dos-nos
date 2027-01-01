# AH.7.749-C15 — grupo de isometrias da forma de comutadores

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53124998772`; job `verify` e etapa de verificação concluídos com sucesso).

Considere V=F₂³, T=F₂² e a forma
β(u,v)=(u₁v₃+u₃v₁, u₂v₃+u₃v₂), obtida na AH.746.
Queremos classificar os pares (A,B)∈GL(V)×GL(T) que satisfazem
β(Au,Av)=Bβ(u,v) para todos u,v.

O núcleo da aplicação induzida Λ²V→T é a reta gerada por
e₁∧e₂. Portanto A preserva essa reta. Isso equivale a preservar
U=span(e₁,e₂), pois A é invertível. Em blocos, necessariamente
A tem a forma
A = [[P,q],[0,1]],
com P∈GL(2,F₂) e q∈F₂². A terceira diagonal é 1 porque
F₂ tem um único escalar não nulo.

Para u=(p,z), v=(r,s), com p,r∈F₂² e z,s∈F₂,
β(u,v)=s p+z r. Sob A:
β(Au,Av)=s(Pp+qz)+z(Pr+qs)=P(sp+zr),
pois os dois termos qs z s cancelam em característica dois.
Logo B=P. Reciprocamente, todo par dessa forma é uma isometria.

Concluímos:
Isom(β) = { ( [[P,q],[0,1]], P ): P∈GL(2,F₂), q∈F₂² }.
Assim |Isom(β)|=6·4=24 e o grupo é
F₂² ⋊ GL(2,F₂) = AGL(2,2) ≅ S₄.

O verificador enumera os 168 elementos de GL(3,2) e os seis de
GL(2,2), conferindo a identidade bilinear para todos os vetores;
recupera exatamente 24 pares e confirma a forma em blocos.

## Limites

Este é o grupo de isometrias da forma de comutadores, não
automaticamente Aut(N_v). Um automorfismo de N_v induz uma
isometria de β, mas a recíproca depende dos dados de levantamento
e quadrados centrais. Portanto a imagem de Aut(N_v) em Isom(β)
é um subgrupo ainda a determinar. Escopo: modelos M1–M3; sem
identificação da colagem original C15 ou conclusão sobre Wh(C15).
