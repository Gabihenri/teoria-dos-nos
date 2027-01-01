# AH.7.755-C15 — obstrução de cisão e fator de extensão

**Data:** 2027-01-01  
**Estado:** auditoria algébrica registrada; CI pendente.

A AH.751 identifica um grupo finito G de automorfismos dos dados
de comutador e quadrado: G≅S₄ nos regimes M1 (todo k) e M2/M3
(k≥2), e G≅D₈ em M2/M3 (k=1). A verificação desta etapa confirma
que os pares (A,B) são fechados por composição e contêm a identidade.

Isso ainda não prova que
1→K→Aut(N_v)→G→1
cinde. Para uma seção set-theoretic s:G→Aut(N_v), o defeito
c(G₁,G₂)=s(G₁)s(G₂)s(G₁G₂)⁻¹ pertence a K. A seção é
homomórfica exatamente quando c(G₁,G₂)=1 para todos os pares.
Mudar a seção por uma função b:G→K altera c pelo cobordo
não abeliano correspondente. Portanto, a questão é uma obstrução
de extensão (não apenas uma enumeração das isometrias individuais).

A auditoria também fixa uma cautela lógica sobre AH.754:
a fórmula de meia diferença dos quadrados constrói levantamentos
para automorfismos centrais C que preservam as classes de quadrados,
mas a cisão da extensão final por G exige compatibilidade
simultânea entre os levantamentos escolhidos para todos os elementos
de G. A cisão central do subproblema C₀ não implica a cisão de
Aut(N_v)→G.

## Resultado desta etapa

- Confirmada a estrutura de grupo do quociente finito G para
  M1–M3 e k=1,…,8.
- Nenhuma seção homomórfica foi construída.
- Nenhuma obstrução não nula foi ainda demonstrada.
- A extensão final permanece **não decidida**.

## Próximo passo

Construir apresentações explícitas de G (geradores e relações),
escolher levantamentos integrais dos geradores e calcular os
defeitos nas relações. Se os defeitos puderem ser eliminados por
elementos de K, obter uma seção; caso contrário, certificar a
obstrução.

## Limites

Escopo dos grupos auxiliares B₀ dos modelos M1–M3. Não identifica
a colagem original C15 nem resolve Wh(C15).
