# AH.7.884 — Isotopia explícita por gráficos entre os arcos PL e a forma corrigida

**Data:** 01/01/2027  
**Estado:** homologada no escopo declarado; CI final `53218298563` concluída com sucesso.  
**Pré-requisito:** AH.882, reexecutada no mesmo workflow.

## Objetivo

Substituir, para a passagem entre o representante PL extremo de C (AH.871) e o arco analítico corrigido do Capítulo 33 (AH.867), a invocação abstrata do teorema de isotopia de arcos por uma isotopia explícita de gráficos.

## Construção

Fixe um dos painéis e escreva `f(x)=-x+t(1-4x²)`, com `t=+1/4` para Before e `t=-1/4` para After. Seja `g(x)` a interpolação linear por partes dos quatro nós do arco C do representante PL: os dois extremos e os dois cruzamentos marcados AC e BC. Os quatro nós pertencem exatamente ao gráfico de f; portanto, g e f coincidem nos extremos e nos dois cruzamentos.

Defina, para `s∈[0,1]`,

`f_s(x)=(1-s)g(x)+s f(x)`, para `x∈[-1/2,1/2]`.

Cada `f_s` é contínua e seu gráfico é um arco próprio com os mesmos extremos. A construção é explícita, embora os arcos intermediários em geral não sejam PL: são combinações de uma função linear por partes com uma função quadrática. Por isso, esta etapa é chamada isotopia explícita por gráficos, não isotopia PL.

## Verificações exatas

O verificador `verificadores/tn_v_008_explicit_graph_arc_isotopy.py` reexecuta AH.882 e confirma, para Before e After:
- a coordenada x dos quatro nós é estritamente crescente;
- os dois nós interiores são exatamente os cruzamentos AC e BC e pertencem simultaneamente a g e f;
- `f(x)` e `f(x)-x` são estritamente decrescentes no intervalo (as derivadas são negativas no interior; os valores de fronteira são não positivos);
- os valores nodais de `g(x)` e `g(x)-x` são estritamente decrescentes, logo suas interpolações PL também o são;
- para todo s, `f_s` e `f_s-x` são combinações convexas de funções estritamente decrescentes, logo cada um tem exatamente um zero, nos nós AC e BC, respectivamente;
- A e B permanecem fixos e se cruzam unicamente na origem; em `x=0`, g e f têm o mesmo sinal estritamente não nulo, impedindo que C_s passe pela origem;
- os extremos e os dois cruzamentos marcados permanecem fixos durante a isotopia.

Resultados de CI `53218298563` (success): AH.882 reexecutada e aprovada; os painéis Before/After passaram; as diferenças `f`, `f-x`, `g` e `g-x` foram verificadas estritamente decrescentes nos intervalos apropriados; a isotopia de gráficos não cria cruzamentos adicionais e preserva os três cruzamentos identificados.

## Consequência e limites

Para cada painel, a passagem do arco PL C ao arco analítico corrigido C é agora dada pela fórmula `f_s`, sem depender apenas da existência abstrata de uma isotopia de arcos. A e B não se movem. Como os fios ocupam níveis espaciais distintos, essa isotopia de arco pode ser considerada separadamente em uma faixa de altura em torno de C, sem colisão com A ou B.

Esta etapa não constrói ainda uma fórmula explícita para a isotopia entre o arco SVG original e o representante PL de AH.871; essa passagem continua apoiada no teorema PL de isotopia de arcos usado em AH.882. Também não fornece uma única fórmula global para toda a composição Before→After. Não há afirmação de conjugação ponto a ponto nem de mapa planar simultâneo dos três fios.

## Rastreabilidade

- Verificador: `verificadores/tn_v_008_explicit_graph_arc_isotopy.py`.
- Workflow: `.github/workflows/tn-v-008-explicit-graph-arc-isotopy.yml`.
- CI final: `53218298563`.

**Conclusão:** a passagem do representante PL da forma normal para o arco analítico corrigido foi explicitada por uma isotopia de gráficos, com extremos e cruzamentos fixos e sem cruzamentos adicionais. A ponte SVG→PL permanece uma etapa separada.