# AH.7.822-C15 — sistema linear para seção global finita

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53151225976, job 164590127811, etapa Verify affine linear section systems.

## Resultado

Para cada modelo M2 e M3, nos níveis k=1,2,3, o
verificador encontrou uma seleção de levantamentos dos
geradores que satisfaz todas as relações de apresentação:

- k=1: quociente D8, relações r⁴=s²=1 e srs=r⁻¹;
- k=2,3: quociente S4, relações s²=t³=(st)⁴=1.

Para cada par de transformações centrais dos geradores,
as correções lineares L₁,L₂: F₂³→F₂⁴ foram tratadas como
24 incógnitas sobre F₂. As relações produzem um sistema
afim linear; a eliminação de Gauss encontrou solução em
cada um dos seis casos. O CI reportou global-section
solution=True em M2/M3 para k=1,2,3.

Como as relações são apresentações verificadas de G e
os geradores projetam para geradores, isso dá uma seção
homomórfica para cada extensão dos quocientes finitos
de classe dois examinados.

## Correção metodológica

A AH.821 inicial, que examinava somente os cochains
quadráticos canônicos, era insuficiente para decidir
existência de seção. A enumeração bruta de todas as
correções lineares foi onerosa e teve execuções pendentes.
A AH.822 substituiu-a por sistemas afins exatos em F₂,
incluindo todas as 24 coordenadas lineares dos dois
levantamentos de geradores. As conclusões da AH.821 não
são utilizadas.

## Limites

O resultado prova cisão apenas das extensões finitas
de classe dois construídas para M2/M3 e k=1,2,3. Não
prova a cisão integral de
1→K→Aut(N_v)→G→1, porque os quocientes finitos não
controlam automaticamente o núcleo integral, incluindo
Γ(2). Não identifica os modelos com a colagem original
C15 e não determina Wh(C15).
