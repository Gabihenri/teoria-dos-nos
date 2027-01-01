# AH.7.842 — deduplicação de eventos e auditoria de colinearidade persistente

**Data:** 01/01/2027  
**Escopo:** TN-V-008, Teoria dos Nós.  
**Estado:** implementação criada; CI pendente.

## Motivação

AH.841 classifica cada raiz por determinante-fonte, de modo que um mesmo instante algébrico pode aparecer mais de uma vez para o mesmo par de segmentos. A AH.842 agrupa esses registros por igualdade algébrica exata e explicita os determinantes identicamente nulos, que não possuem conjunto discreto de raízes.

## Método

Para cada par de segmentos móveis, o verificador:
1. constrói os quatro polinômios de orientação;
2. registra separadamente os polinômios identicamente nulos;
3. isola as raízes reais em (0,1);
4. classifica cada registro por interseção própria, contato de extremo ou mero evento de reta-suporte;
5. agrupa registros do mesmo par de segmentos e instante algébrico usando máximo divisor comum e raiz isolada comum.

Também identifica os pares em que os quatro polinômios são identicamente nulos, caso de colinearidade persistente da reta-suporte ao longo de toda a interpolação.

## Limites

A deduplicação é por par de segmentos e instante, não uma prova de exaustividade do inventário geométrico. Polinômios de orientação identicamente nulos são sinalizados, mas a classificação completa da sobreposição de segmentos durante todo o intervalo exige análise adicional. Não há certificado de isotopia ambiente nem de preservação de alturas.

## Próxima etapa

AH.843: análise unidimensional exata dos intervalos de colinearidade persistente, com projeções racionais e partição por eventos de coincidência/ordem dos extremos.


## Estado da CI — 01/01/2027

Workflow `Verify AH.7.842 deduplicated finite-segment events`, run `53193236660`: **em execução** na última consulta. Nenhum resultado numérico da AH.842 está homologado ainda.


## Resultado homologado da CI — 01/01/2027

Run `53193236660`: **success**. O verificador examinou 394 pares de segmentos, 214 registros brutos de raízes e 214 grupos deduplicados par-tempo. As classes foram 0 `proper-intersection`, 0 `endpoint-contact` e 214 `support-line-only`. Nenhum par apresentou polinômio de orientação identicamente nulo: 0 pares com pelo menos um e 0 pares com os quatro. Portanto, a busca de colinearidade persistente não encontrou candidatos nesta parametrização e neste inventário. Isso não prova exaustividade dos eventos nem isotopia.
