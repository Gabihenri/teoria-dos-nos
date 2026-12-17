# Diário — objeção algébrica à compressão residual de Carmi–Cohen

**Data:** 17/12/2026  
**Projeto:** Teoria dos Nós

Foi localizada uma auditoria externa detalhada do preprint Carmi–Cohen v1. Ela distingue cuidadosamente a conjectura principal do pacote intermediário de compressão de grau.

## Reprodução feita nesta pesquisa

A auditoria fornece a recorrência residual
[
V_L=x^4V_{L-2}+x^2-x^4+x^6-x^8,
quad V_1=x^2+x^6-x^8,
]
para L ímpar. Iterando:
[
V_L=x^{4m}(x^2+x^6-x^8)
 +(x^2-x^4+x^6-x^8)sum_{j=0}^{m-1}x^{4j},
quad L=2m+1.
]

Implementamos independentemente a mudança de base (x^2=px+1), (V=A(p)+xB(p)). Os resultados são:
- L=1: grau p 7, coeficiente líder de B igual a -1;
- L=3: grau p 11, coeficiente líder -1;
- L=5: grau p 15, coeficiente líder -1;
- L=23: grau p 51, coeficiente líder -1.

A fórmula algébrica dá grau (2L+5). Portanto, o crescimento é ilimitado no comprimento L, caso a recorrência represente corretamente a família geométrica marcada.

## Consequência condicional

A auditoria externa argumenta que Proposition 5.12 + Theorem 5.6 + Lemma 5.8 imporiam, para um hospedeiro de três cruzamentos, teto residual uniforme 22. O estado L=23 teria grau 51. Isso seria incompatível com o pacote universal de compressão.

**Limite:** não reproduzimos ainda a identificação diagramática da família anti-paralela, nem provamos que todas as hipóteses geométricas dos lemas estão satisfeitas. Assim, o resultado registrado é uma objeção condicional à cadeia intermediária, não refutação do teorema principal e não contraexemplo à conjectura de Jones.

## Segunda objeção

Outra auditoria externa alega que G2, em Proposition 5.12, muda os quatro clasp crossings e reorienta o componente fechado. Alega também certificado de bracket de 7 cruzamentos com spans incompatíveis. A reconstrução PD/figuras ainda não foi refeita por nós; manter como hipótese crítica pendente.

## Arquivos
- `fundamentals/auditoria-compressao-residual-carmi-cohen-2026.md`
- `scripts/verify_carmi_cohen_residual_degree.py`
- `scripts/tests/test_carmi_cohen_residual_degree.py`
- workflow específico e este diário.

## Próxima etapa
Reconstruir os diagramas PD diretamente das figuras do artigo, validar portos, orientação, sinais de cruzamento e fechos. Só então testar o certificado de bracket e decidir se G2 falha. Até lá, manter status de preprint com alegação de solução sob auditoria.

## CI de reprodução algébrica

Workflow `50134978477`: **success**. A rotina e os três testes unitários passaram. Foram reproduzidos graus 7, 11, 15 e 51 para L=1,3,5,23 e coeficiente líder de B igual a -1.

A aprovação certifica somente a aritmética da recorrência fornecida. Não certifica que a recorrência decorre do diagrama geométrico do artigo nem que as hipóteses de Proposition 5.12 se aplicam.


## Correção metodológica posterior — 17/12/2026

A conclusão anterior de que G2 estaria refutado foi retirada. A CI do bracket valida somente os três códigos PD inseridos, não sua transcrição das figuras. O PDF integral foi lido: a p. 45 apresenta o argumento G2 (R3/R1 nas duas extremidades e inserção de um par R2 cancelável), e a p. 46 ilustra L=3. Ainda não derivamos PDs independentemente dessas figuras.

A revisão externa de dependências também declara que a objeção do grau residual não dá veredito isolado sobre G2. Portanto G2 fica **sob auditoria**, sem conclusão de falha. Ver `fundamentals/correcao-auditoria-G2-carmi-cohen-2026-12-17.md`. A CI `50135355763` permanece uma verificação aritmética condicional aos PDs fornecidos.
