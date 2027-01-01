# AH.7.751-C15 — isometrias da forma que preservam os dados de levantamento

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53125365720`; job `verify` e etapa de verificação concluídos com sucesso).

Para o normalizador canônico N_0=N_Q(B_0), ponha
Z=Z(N_0)=L_k/N e V=N_0/Z≅F₂³. A extensão central é determinada
pelos comutadores β:Λ²V→T=[N_0,N_0] e pelos quadrados
q:V→Z/2Z. Uma isometria (A,B) de β levanta se existe uma
automorfia de Z que induza B em T e satisfaça q(Au)=Cq(u).

Como Z≅Z²⊕C₂², em uma decomposição Z/2Z=T⊕F₂² a ação induzida
por uma automorfia do centro tem forma
(t,f)↦(B t+F f,U f), com U∈GL(2,F₂), F arbitrária e
B∈GL(2,F₂). Todo U mod 2 se levanta a GL(2,Z), e F se levanta
a uma matriz integral. Assim a condição finita sobre q é suficiente
para levantar a automorfia do centro; junto com a preservação de β,
ela preserva a apresentação da extensão central.

Os dados de q foram calculados em coordenadas integrais de L_k:
q(y₁)=e_{i₁}, q(y₂)=e_{i₂}, q(x)=a, e
q(αe₁+βe₂+γe₃)=αq(y₁)+βq(y₂)+γq(x)
+αγ c₁+βγ c₂ (mod 2Z).
Aqui c_i=2^{k−1}D_i, escritos na base de L_k, e
x=g, y_i=t_{2^{k−1}u_i}. A paridade dos vetores c_i é a parte
sensível ao parâmetro k.

A enumeração exata dos 24 pares de isometrias de β, combinada com
todas as ações possíveis U e F no centro, dá:

- M1: 24 isometrias levantáveis para todo k≥1; imagem ≅S₄.
- M2: 8 para k=1 (grupo D₈); 24 para k≥2 (grupo S₄).
- M3: 8 para k=1 (grupo D₈); 24 para k≥2 (grupo S₄).

Para os casos de ordem oito, a distribuição de ordens é
1 elemento de ordem 1, 5 de ordem 2 e 2 de ordem 4,
caracterizando D₈, não C₂³.

A diferença entre k=1 e k≥2 em M2/M3 vem da paridade dos
coeficientes 2^{k−1}D_i nas coordenadas do centro. A classificação
refere-se à imagem de Aut(N_0) em Isom(β), não ao grupo completo
Aut(N_0), que também contém automorfismos centrais com ação trivial
no quociente V.

## Limites

O cálculo usa o maximal abeliano canônico B_0 e os modelos integrais
M1–M3. Outros B_v podem ter dados de quadrados diferentes; serão
auditados separadamente. Não identifica a colagem original C15 nem
resolve Wh(C15).
