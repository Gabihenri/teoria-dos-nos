# Etapa 465 — escalabilidade em largura e comprimento — 15/12/2026

## 1. Pergunta

A Etapa 464 estabeleceu uma representação por partições de \(2n\) terminais, com no máximo \(B_{2n}\) estados canônicos para tranças de largura fixa \(n\). Aqui medimos quantos estados são realmente alcançados em famílias de palavras de tranças e como o custo varia com o comprimento.

## 2. Famílias experimentais

Foram definidas famílias determinísticas:
- potência positiva de um único gerador;
- um único gerador com sinais alternados;
- geradores adjacentes em ciclo, todos positivos;
- geradores adjacentes em ciclo com sinais alternados.

As larguras testadas são 2, 3 e 4 fios. Os comprimentos variam até 32 cruzamentos nas famílias de um gerador, até 24 nas famílias cíclicas de 3 fios e até 16 na família cíclica de 4 fios.

## 3. Cotas de Bell

Os limites combinatórios usados são:
\[
B_4=15,\qquad B_6=203,\qquad B_8=4140.
\]
São limites para todas as partições possíveis dos terminais da fronteira; o algoritmo pode alcançar apenas uma fração pequena desses estados.

## 4. Método de medição

Para cada caso, registramos:
- número máximo de estados vivos em uma camada;
- estados na camada final;
- transições realizadas;
- soma dos tamanhos das camadas;
- tempo de execução;
- pico de memória rastreado por \`tracemalloc\`.

Para comprimentos limitados, calculamos também a soma de estados bruta da Etapa 460 e exigimos igualdade simbólica exata. Os limites de comparação bruta são 16 cruzamentos para duas tranças, 10 para três e 8 para quatro.

Os tempos e picos de memória são dependentes do ambiente. O certificado guarda as medidas completas, não apenas médias.

## 5. Interpretação

A cota de Bell não deve ser confundida com a quantidade efetivamente alcançada. A estrutura da palavra e os cancelamentos de coeficientes podem reduzir o conjunto vivo. Para largura fixa, o espaço de conectividades é finito; portanto, a quantidade de estados pode saturar com o comprimento. Isso não garante tempo constante por cruzamento: os coeficientes Laurent podem crescer e tornar a aritmética simbólica mais cara.

Não se afirma aceleração universal. A comparação deve separar:
1. custo de transições de conectividade;
2. custo de manipulação de polinômios;
3. memória dos estados vivos;
4. custo da enumeração bruta.

## 6. Referências e enquadramento

O uso de estados de conectividade e álgebras de Temperley–Lieb é parte da literatura estabelecida sobre o colchete de Kauffman e invariantes de nós. Esta etapa é uma experiência computacional de escalabilidade, não uma alegação de método inédito.

Referências-base:
- Louis H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407.
- V. F. R. Jones, “A polynomial invariant for knots via von Neumann algebras”, *Bulletin of the AMS* 12 (1985), 103–111.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.

## 7. Próxima etapa — 466

Usar os dados desta etapa para separar o custo combinatório do custo algébrico:
- representar coeficientes Laurent em vetores esparsos de inteiros;
- comparar com SymPy;
- medir crescimento do suporte e dos coeficientes;
- identificar se o gargalo é o número de estados ou a expansão algébrica;
- manter igualdade exata com o algoritmo de referência.

## Arquivos

- Verificador: \`scripts/borromean_stage465_width_length_scaling.py\`
- Certificado: \`certificados/borromean_stage465_width_length_scaling.json\`
- Workflow: \`.github/workflows/borromean-stage465.yml\`

**Status:** aguardando CI.


## Resultados homologados — CI 49542821126

A execução concluiu em sucesso. Foram medidos 40 casos e aprovadas 18 comparações exatas com força bruta. Máximos observados de estados simultâneos: 2 (largura 2), 5 (largura 3) e 14 (largura 4), diante dos limites de Bell 15, 203 e 4140, respectivamente.

Os estados alcançados ficaram muito abaixo dos limites teóricos nas famílias determinísticas testadas. A família de geradores cíclicos de largura 4 foi a mais exigente em estados (14); ainda assim, não se aproximou do limite de 4140. A família alternada de largura 2 manteve apenas 2 estados e baixo consumo de memória nos comprimentos até 32.

O certificado JSON foi preenchido com as 40 linhas de benchmark extraídas dos logs oficiais da execução. Tempos e memória são específicos do runner do GitHub Actions. Esta evidência não permite generalizar o comportamento para palavras arbitrárias.
