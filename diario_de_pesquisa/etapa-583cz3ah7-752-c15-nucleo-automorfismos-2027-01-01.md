# AH.7.752-C15 — núcleo da ação de automorfismos

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada corrigida (run `53125534608`; job `verify` e etapa de verificação concluídos com sucesso).

Seja N=N_v e Z=Z(N). Consideramos Aut(N)→Isom(β),
que registra a ação em V=N/Z e T=[N,N]. Seu núcleo age
trivialmente em V e T.

Em uma decomposição Z/2Z=T⊕F₂², uma automorfia do centro que
fixa T ponto a ponto tem forma C(t,f)=(t+Ff,Uf), com
U∈GL(2,Z) reduzido módulo 2 e F∈M₂(F₂). Para pertencer ao
núcleo, deve fixar todas as classes de quadrados q(e₁), q(e₂),
q(e₃). Se f_i é a componente livre de q(e_i), as condições são
U f_i=f_i e F f_i=0 para i=1,2,3. Cada escolha compatível
determina os deslocamentos centrais dos levantamentos por
(C(s_i)-s_i)/2.

A enumeração correta das três classes fornece:
- M1: estabilizador residual de ordem 8 para todo k≥1;
- M2 e M3: ordem 1 para k=1 e ordem 8 para k≥2.

Na decomposição adotada, para M2/M3 em k=1 as classes q(e₁)
e q(e₃) têm componentes livres independentes. Portanto U deve
fixar uma base de F₂² e F deve anular ambas, forçando U=I e F=0.
A primeira versão do verificador não impunha todas essas condições;
foi corrigida antes da homologação.

Em todos os casos o núcleo integral é infinito: contém a pré-imagem
de identidade módulo 2 em GL(2,Z), isto é, Γ(2), com F=0.
A imagem residual finita tem as ordens acima.

## Limites

O resultado descreve o núcleo da ação em V e T. Não fornece
sozinho a extensão completa de Aut(N) por sua imagem em Isom(β),
nem determina Out(N). Vale para o normalizador canônico B₀ dos
modelos codificados M1–M3. Não identifica a colagem original C15
nem resolve Wh(C15).
