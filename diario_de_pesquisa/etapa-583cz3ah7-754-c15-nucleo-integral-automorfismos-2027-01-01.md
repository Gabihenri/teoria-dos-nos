# AH.7.754-C15 — estrutura integral do núcleo de automorfismos

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada corrigida (run `53125836411`; job `verify` e etapa de verificação concluídos com sucesso). A primeira execução falhou por erro na enumeração das matrizes F; o iterador foi corrigido e a execução seguinte passou.

Seja C₀ a imagem integral, no centro, do núcleo de
Aut(N_v)→G, onde G é a imagem levantável da AH.751.
Na decomposição Z/2Z=T⊕F₂², seus elementos têm forma
C(t,f)=(t+Ff,Uf), com U∈GL(2,Z), e devem fixar as três
classes de quadrados. Se W é o subespaço gerado pelas componentes
livres f_i de q(e_i), então U|W=I e F|W=0.

A verificação exata para k=1,…,8 encontra:
- M1, todo k: dim W=1;
- M2/M3, k=1: dim W=2;
- M2/M3, k≥2: dim W=1.

Consequentemente:
- Se dim W=1, escolha w≠0 gerador. Então
  C₀={(F,U): Uw=w (mod 2), Fw=0}. O grupo de reduções U
  tem ordem 2 e as matrizes F permitidas têm ordem 4.
  Como U induz identidade no quociente F₂²/W, F∘U=F;
  logo C₀≅C₂²×Γ_w, onde
  Γ_w={U∈GL(2,Z): Uw≡w (mod 2)}.
  Γ_w tem índice 3 em GL(2,Z).
- Se dim W=2, U≡I (mod 2) e F=0. Assim C₀=Γ(2),
  o subgrupo principal de congruência de nível 2 em GL(2,Z),
  de índice 6.

A construção dos levantamentos também dá uma cisão explícita.
Para geradores x_i com quadrados q_i, defina
z_i(C)=(C(q_i)-q_i)/2. A compatibilidade módulo 2 garante
z_i(C) integral. A regra x_i↦x_i z_i(C), z↦C(z)
define o levantamento. A identidade
z_i(CD)=z_i(C)+C(z_i(D))
mostra que esses levantamentos formam uma seção homomórfica.
Como C₀ fixa T ponto a ponto, sua ação sobre
H=Hom(V,T) é trivial. Portanto, para as apresentações
codificadas, o núcleo K admite a descrição
K≅C₂⁶×C₀.

## Consequência

Para M1 em todo k e M2/M3 com k≥2:
K≅C₂⁸×Γ_w.
Para M2/M3 com k=1:
K≅C₂⁶×Γ(2).

## Limites

A sequência 1→K→Aut(N_v)→G→1 ainda não foi provada cindida.
A etapa não determina Out(N_v). A análise é dos normalizadores
canônicos B₀ nos modelos auxiliares M1–M3, não da colagem C15.
