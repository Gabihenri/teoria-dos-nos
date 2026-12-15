# Etapa 565 — compatibilidade entre trança, código de Gauss e mapa combinatório — 15/12/2026

## Objetivo

Verificar, em um mesmo exemplo controlado, se três codificações do enlace de Hopf descrevem os mesmos encontros orientados:
1. fecho de trança;
2. código de Gauss assinado;
3. mapa combinatório por darts e permutações.

A etapa reutiliza resultados anteriores em vez de reconstruir os motores gerais: Etapa 368 (códigos de Gauss assinados), Etapa 497 (fechos de tranças), Etapa 513 (convenção positiva do Hopf), Etapa 563 (mapa combinatório) e Etapa 564 (componentes sem cruzamentos).

## 1. Convenções

A trança positiva de duas cordas é o fecho de
[
widehat{sigma_1^2}.
]
Fixamos explicitamente que, em um gerador positivo (sigma_1), o fio que ocupa a posição esquerda imediatamente antes do cruzamento passa por cima do fio da posição direita. Cada cruzamento recebe sinal (+1), e as duas ocorrências no código de Gauss recebem o mesmo sinal, uma marcada (O) e outra (U).

No mapa da Etapa 563, mantemos
[
ho=	aucircalpha,
]
com representantes orientados ((a,C)) e ((b,D)). Os pares superiores são ((a,c)) no vértice (X) e ((B,D)) no vértice (Y). A calibração de sinal é herdada da identificação positiva da trança, não da rotação planar isolada.

## 2. Derivação pelo fecho de trança

A palavra (sigma_1^2) troca as posições dos fios duas vezes, portanto a permutação de extremidades é a identidade. O fecho tem duas componentes.

Com a convenção de sobreposição acima:
- componente 1: primeiro cruzamento por cima, segundo por baixo;
- componente 2: primeiro cruzamento por baixo, segundo por cima.

Os dois cruzamentos são positivos. Após identificar os cruzamentos da trança com (X,Y), os códigos de Gauss orientados são
[
G_1=((X,O,+1),(Y,U,+1)),
]
[
G_2=((X,U,+1),(Y,O,+1)).
]

## 3. Derivação pelo mapa combinatório

O verificador percorre os representantes ((a,C)) e ((b,D)). Em cada vértice, identifica o par local de (	au) e consulta a marcação over da Etapa 563:
- ((a,C)): (X) é over e (Y) é under;
- ((b,D)): (X) é under e (Y) é over.

Com a convenção positiva herdada da Etapa 513, os sinais atribuídos são (+1) nos dois cruzamentos. O resultado coincide termo a termo com os códigos derivados do fecho da trança.

## 4. Controles sem cruzamentos

A mesma função de fecho de trança verifica:
- trança identidade de uma corda: uma componente, código de Gauss vazio;
- trança identidade de duas cordas: duas componentes, dois códigos vazios;
- trança identidade com zero cordas: enlace vazio, nenhuma componente e nenhum código.

Assim, a ausência de encontros no código de Gauss não determina por si só o número de componentes. A quantidade de fios da trança e seu fecho fazem parte dos dados.

## 5. Verificações

O script `scripts/hopf_three_encoding_stage565.py` confere:
1. permutação de extremidades e ciclos do fecho de (sigma_1^2);
2. sinais positivos dos dois cruzamentos;
3. uma ocorrência over e uma under por cruzamento;
4. igualdade termo a termo entre os códigos de Gauss obtidos da trança e do mapa;
5. um componente no fecho da trança identidade de uma corda;
6. duas componentes no fecho da trança identidade de duas cordas;
7. distinção do enlace vazio.

O certificado JSON registra convenções, palavras, representantes e controles. A CI verifica também os campos centrais do certificado.

## 6. Limites

- A comparação é para fixtures explicitamente especificados; não é um conversor geral de qualquer mapa de rotação em trança.
- O sinal dos cruzamentos do mapa é calibrado pela convenção positiva da trança e da Etapa 513; não é deduzido apenas de (alpha,sigma,	au).
- Códigos de Gauss iguais neste exemplo não constituem um teorema geral de classificação de enlaces.
- Não foi implementado um decisor de isotopia ambiente nem equivalência geral por movimentos de Reidemeister.
- Nenhuma alegação de novidade ou prioridade é feita.

## Conclusão

Para o Hopf positivo, as codificações por fecho de trança, código de Gauss assinado e mapa combinatório produzem exatamente os mesmos encontros por componente e os mesmos sinais. Os controles de trança identidade preservam a distinção entre unknot, unlink de duas componentes e enlace vazio.

## Próxima etapa

Etapa 566: construir testes de robustez sob mudanças de ponto inicial e orientação dos ciclos de Gauss, distinguindo transformações de representação de alterações reais de orientação ou espelhamento do diagrama.

## Homologação

CI aprovada: execução `49629098860`, job `verify` concluído com `success`. O log confirma a igualdade dos códigos de Gauss derivados da trança e do mapa, os sinais positivos dos cruzamentos e os três controles de fecho sem cruzamentos.
