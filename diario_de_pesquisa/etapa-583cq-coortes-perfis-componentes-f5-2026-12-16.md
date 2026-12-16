# Etapa 583-CQ — coortes de perfis exatos dos componentes

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; CI pendente.

## 1. Pergunta

A Etapa 583-CP encontrou déficits algébricos repetidos (1, 69, 87, 92, 105 e valores maiores) em muitos componentes. Nesta etapa verificaremos se esses valores fazem parte de perfis de bloco integralmente repetidos.

## 2. Método

Para cada componente não trivial, calcular e agrupar a assinatura:
- número de linhas;
- número de colunas;
- número de arestas (coeficientes não nulos);
- posto estrutural;
- posto algébrico exato sobre F5;
- nulidade estrutural;
- déficit algébrico.

O cálculo reproduz a decomposição do grafo e as duas eliminações gaussianas esparsas exatas da etapa anterior. Exige concordância dos vetores de posto por componente entre as duas ordens de pivoteamento, além da reprodução dos totais globais.

## 3. Interpretação pretendida

Perfis idênticos indicam componentes com as mesmas dimensões e estatísticas de incidência/posto. Isso é evidência de repetição estrutural dos perfis, mas **não** prova que os grafos sejam isomorfos, nem que as matrizes de coeficientes sejam equivalentes por permutação ou transformação de base.

## 4. Limites

A etapa não calcula isomorfismos de grafos, equivalências de matrizes, bases canônicas do núcleo ou conjugação não linear. Seu propósito é identificar famílias de componentes para orientar auditorias mais fortes.
