# AH.7.835 — isolamento exato das raízes dos eventos da candidata PL

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; TN-V-008, continuação da AH.834.  
**Estado:** verificador de isolamento algébrico exato preparado; classificação topológica dos eventos permanece separada.

## 1. Objetivo

A AH.834 reduziu a candidata linear de extremos fixos a determinantes de orientação com coeficientes racionais e grau no máximo dois. A AH.835 isola exatamente as raízes reais desses polinômios no intervalo temporal aberto \(0<t<1\).

## 2. Método

O verificador reconstrói as poligonais a partir do SVG, repete o transporte racional da AH.833 e usa a mesma subdivisão comum da AH.834. Cada determinante é convertido em um polinômio sobre \(\mathbb Q\).

A rotina de isolamento real de raízes é aplicada com aritmética exata, produzindo intervalos racionais isolantes e multiplicidades. Polinômios identicamente nulos são registrados separadamente, pois representam alinhamento persistente e exigem análise própria.

## 3. Interpretação cautelosa

Uma raiz de determinante é apenas um evento candidato. Ela pode corresponder a:
- mudança de orientação sem interseção dos segmentos finitos;
- contato ou tangência;
- cruzamento efetivo;
- evento simultâneo em mais de um par de segmentos;
- colinearidade persistente, se o polinômio for identicamente nulo.

Por isso, a contagem de raízes não equivale à contagem de cruzamentos proibidos. A próxima obrigação é agrupar raízes coincidentes, testar os parâmetros algébricos e classificar as interseções dos segmentos finitos.

## 4. Verificação e limites

O workflow instala SymPy e executa isolamento exato. O relatório da CI é a fonte dos números efetivamente observados. Não se antecipa aqui uma contagem antes da execução.

Mesmo uma classificação completa desta candidata não provará inexistência de outra isotopia caso a candidata falhe. O levantamento espacial e a preservação da ordem A>B>C também permanecem obrigações explícitas.

## 5. Próxima etapa

AH.836: classificar os eventos isolados, verificar simultaneidade e testar interseção de segmentos nos intervalos algébricos. Produzir certificado de ausência de cruzamentos extras ou documentar a primeira falha concreta da candidata.


## 6. Resultado da CI

A execução GitHub Actions 53192014121 concluiu com sucesso. O verificador encontrou 1.576 polinômios de evento, todos de grau no máximo 2, e 214 raízes reais em 0<t<1, contadas com multiplicidade. Os intervalos isolantes apresentados pelo SymPy foram não racionais para as 214 raízes reportadas. O resultado confirma o isolamento algébrico implementado, mas não classifica os eventos como cruzamentos efetivos ou proibidos.
