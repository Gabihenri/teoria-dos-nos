# AH.7.632-C15 — critério de descida à estrutura toroidal: rede e holonomia linear

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI aprovada (run `53075427096`, job `164352536724`).

## Questão

As transformações lineares racionais usadas em AH.631 representam automaticamente automorfismos do toro e preservam os modelos afins? A etapa separa a invariância vetorial do grafo de candidatos da condição aritmética necessária para descer ao quociente.

## Critério auditado

Uma matriz linear A representa um automorfismo do toro padrão R⁴/Z⁴ se, e somente se, A pertence a GL(4,Z). Para preservar a parte linear H da holonomia nas coordenadas fixadas, uma condição suficiente e aqui testada é AH=HA. Isso ainda não garante preservação da transformação afim completa: a parte translacional a também precisa ser compatível.

## Método

O verificador retoma as sete matrizes racionais explícitas de AH.631. Para cada modelo M1–M3, calcula exatamente os determinantes, seleciona as matrizes com entradas inteiras e determinante ±1, testa a comutação com a matriz H do modelo e, para as matrizes que passam ambos os filtros, compara a assinatura exata do grafo de candidatos após a transformação dos vetores tangentes.

## Limites

O teste é restrito à família de sete matrizes de AH.631. Não classifica todo o centralizador integral de H, não testa a compatibilidade da parte afim a, não demonstra conjugação entre modelos e não prova que as transformações preservem todos os dados de incidência/colagem do quociente. A condição AH=HA é usada como critério suficiente para preservar H nas coordenadas fixas, não como classificação geral de automorfismos afins.

## Classificação

**Critério algébrico:** A em GL(4,Z) preserva a rede de translações; AH=HA preserva a matriz linear H por conjugação.
**Verificado computacionalmente:** nos três modelos, três das sete matrizes preservam a rede; somente a identidade comuta com H. Foram realizadas três comparações exatas de grafos (CI `53075427096`).
**Em aberto:** compatibilidade da parte translacional afim, descida completa ao quociente e preservação dos dados topológicos globais.
