# Etapa 583-CZ.3-AH.7 — núcleo analítico e testes sintéticos

**Data:** 16/12/2026  
**Estado:** núcleo analítico implementado e CI sintética aprovada; análise do censo real bloqueada até AH.6.

## Implementação

Adicionado `scripts/analyze_stage583cz3ah7_joint_census.py`, sem dependências externas. O programa:
- lê a matriz conjunta 30×2 normalizada do JSON AH.6;
- verifica divisibilidade por quatro em cada célula bruta e igualdade bruto/normalizado;
- verifica o total de 157.435.838.818 ciclos;
- reconcilia as marginais de holonomia com os campos AG;
- reconstrói as 30 classes D8 e reconcilia cada marginal de palavra com o histograma AG;
- calcula distribuições condicionais, entropias marginais/conjunta, informação mútua em bits e (I/\min(H(W),H(H)));
- declara explicitamente o escopo finito e dependente da apresentação.

## Testes sintéticos

Adicionado `scripts/tests/test_stage583cz3ah7_joint_census.py` e workflow `.github/workflows/verify-stage583cz3ah7.yml`.

Controles aprovados:
1. as 256 palavras binárias se particionam exatamente em 30 classes D8;
2. uma tabela uniforme independente produz informação mútua zero;
3. associação binária perfeita produz um bit de informação mútua e normalização igual a um;
4. formato inválido e células negativas são rejeitados.

CI: run **49789195141**, job **153392077733**, concluído com sucesso. Um segundo disparo duplicado após a correção de newline também foi observado em execução; não é necessário para a aprovação já obtida.

## Limitações preservadas

A execução real exige o artefato AH.6 homologado. Não foram calculadas métricas reais nem inferida associação. O núcleo atual não recebe contribuição conjunta por componente; portanto análises leave-one-component-out de informação mútua exigirão uma extensão do formato do artefato. Os campos de concentração total por componente existentes no AH.6 podem ser usados apenas para concentração de C8 total, não para concentração específica das 60 células.

A palavra L/R continua sendo dependente da apresentação/rotulação da matriz; nenhuma invariância topológica ou causalidade é alegada.

**Autoria:** Leandro Sabino dos Santos.

## Complemento — robustez por componente

O pós-processador passou a aceitar o campo opcional `joint_by_component_cycles`, com uma matriz 30×2 por componente. Quando presente, exige que a soma exata de todas as matrizes reproduza a matriz global e calcula:
- informação mútua de cada componente não vazio;
- resumo descritivo (mínimo, mediana, média e máximo);
- distribuição da informação mútua global após retirar cada componente individualmente.

A ausência do campo é reportada explicitamente como indisponibilidade, sem fabricar estimativas. Foram acrescentadas funções e testes sintéticos para reconciliação e leave-one-component-out. CI da versão com essa extensão: run 49789374579, job 153392696604, concluída com sucesso; integração opcional no relatório foi acrescentada em commit posterior e aguarda a nova CI.
A integração opcional do campo `joint_by_component_cycles` no relatório foi verificada pela CI **49789437360**, job concluído com sucesso. O analisador agora informa explicitamente quando o artefato não contém esse campo; não presume que os totais globais substituam dados por componente.
