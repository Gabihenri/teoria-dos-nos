# AH.7.836 — classificação exata dos intervalos entre eventos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; TN-V-008, continuação da AH.835.  
**Estado:** verificador preparado para testar exatamente os intervalos racionais complementares aos intervalos isolantes de raízes.

## 1. Estratégia

A AH.835 fornece intervalos racionais isolantes para raízes dos determinantes de orientação. A AH.836 reúne intervalos sobrepostos em agrupamentos de eventos e escolhe um parâmetro racional em cada componente complementar de \(0<t<1\).

Em cada amostra, as coordenadas dos vértices da candidata são racionais. O verificador calcula exatamente as interseções dos segmentos finitos, sem tolerância numérica, e conta os pontos de cruzamento próprios para cada par de fios.

## 2. Critério

O padrão esperado nos intervalos regulares é um cruzamento próprio por par: AB, AC e BC. Uma célula com contagem diferente é uma falha explícita da candidata naquele intervalo. Uma célula aprovada certifica a contagem no ponto racional amostrado; a constância em toda a célula depende de a lista de eventos ter sido completa e de se classificar adequadamente os casos degenerados.

## 3. Limites

A classificação dos intervalos abertos não classifica, por si só, os instantes algébricos de evento. É preciso examinar tangências, cruzamentos simultâneos, contatos em extremos de segmentos e polinômios identicamente nulos. O verificador também não demonstra automaticamente que a ordem de alturas A>B>C tenha um levantamento espacial contínuo.

Portanto, mesmo uma execução sem falhas nos pontos amostrados não será chamada de isotopia certificada. O resultado é um diagnóstico exato por células, subordinado à classificação completa dos eventos.

## 4. Próxima etapa

AH.837: classificar os próprios instantes algébricos, incluindo multiplicidades, contatos e eventos simultâneos; completar a prova de constância entre eventos e só então decidir se a candidata é válida.


## 5. Resultado CI confirmado — 01/01/2027

A execução `53192411352` (run #3, workflow `Verify AH.7.836 rational event cells`) terminou com **success**. O log registra: 1.576 polinômios de evento; 214 intervalos de raízes isoladas; 108 agrupamentos de eventos; 217 amostras racionais nas células complementares; zero polinômios de orientação identicamente nulos; e um cruzamento próprio por par em todas as 217 amostras. Nenhuma célula falhou no teste de contagem.

Esse resultado confirma os testes pontuais racionais informados, mas não classifica os instantes algébricos nem prova constância em cada célula. Portanto, não é certificado de isotopia.
