# Bigraduação completa da cadeia de s₄(0) no exemplo kht++ — 14/12/2026

## Objetivo

Decodificar a cadeia cíclica publicada para cada componente especial (s_4(0)) no exemplo do nó (3_1), opção `-c2-d), e propagar a bigraduação dos 12 geradores usando os graus dos morfismos da álgebra \\(\\mathcal B\\).

## Fonte computacional primária

Página de saída do kht++:
https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html

Na seção `Khovanov multicurve`, linhas correspondentes à opção `-c2-d`, aparecem quatro componentes (s_4(0)), cada uma com a mesma cadeia e com os seguintes graus iniciais:

- componente 2: (h=-6, q=-19, delta=-7/2);
- componente 3: (h=-10, q=-25, delta=-5/2);
- componente 4: (h=-13, q=-29, delta=-3/2);
- componente 5: (h=-12, q=-27, delta=-3/2).

O primeiro nó da cadeia é o gerador cuja graduação aparece no início da linha. O valor médio de (q) e o metadado (delta_{|}) ao final da linha não são graduações individuais dos geradores.

## Convenções algébricas

A documentação de saída do kht++ explica que as cadeias são cíclicas, que os rótulos omitidos são (D), (S) ou (S^2), e que (D) conecta idempotentes do mesmo tipo, enquanto (S) conecta tipos opostos.

Para a álgebra \\(\\mathcal B\\), usamos:
[
q(D)=-2,\qquad q(S)=-1,\qquad h(D)=h(S)=0.
]
Para uma seta dirigida (x\\xrightarrow{a}y), as condições de homogeneidade são:
[
q(a)+q(y)-q(x)=0,\qquad h(a)+h(y)-h(x)=1.
]
Portanto,
[
q(y)=q(x)-q(a),\qquad h(y)=h(x)+1.
]
A graduação \\(\\delta\\) é calculada por \\(\\delta=q/2-h\\).

## Leitura dirigida da cadeia

A cadeia publicada é:
[
\text{⬯}\xrightarrow{S}\text{⬮}\xrightarrow{D}\text{⬮}
\xrightarrow{S}\text{⬮}\xrightarrow{D}\text{⬮}
\xrightarrow{S}\text{⬯}\xrightarrow{D}\text{⬯}
\xleftarrow{S}\text{⬮}\xleftarrow{D}\text{⬮}
\xleftarrow{S}\text{⬮}\xleftarrow{D}\text{⬮}
\xleftarrow{S}\text{⬯}\xleftarrow{D}.
]
Para evitar ambiguidade, nomeamos os nós na ordem impressa (v_1,\ldots,v_{12}). As setas formam duas ramificações dirigidas a partir de (v_1) até (v_7):

- ramo superior: (v_1\to v_2\to v_3\to v_4\to v_5\to v_6\to v_7), com rótulos (S,D,S,D,S,D);
- ramo inferior: (v_1\to v_{12}\to v_{11}\to v_{10}\to v_9\to v_8\to v_7), com rótulos (D,S,D,S,D,S).

Essa leitura preserva as direções indicadas pelos símbolos à esquerda e à direita; não se deve transformar a cadeia em um caminho orientado monotonicamente da esquerda para a direita.

## Cálculo para a componente 2

Tomando a graduação inicial (v_1=(-6,-19)), obtemos:

| Nó | Idempotente | Predecessor e seta | (h) | (q) | (delta=q/2-h) |
|---|---|---|---:|---:|---:|
| (v_1) | ⬯ | inicial | -6 | -19 | -7/2 |
| (v_2) | ⬮ | (v_1\xrightarrow{S}v_2) | -5 | -18 | -4 |
| (v_3) | ⬮ | (v_2\xrightarrow{D}v_3) | -4 | -16 | -4 |
| (v_4) | ⬮ | (v_3\xrightarrow{S}v_4) | -3 | -15 | -9/2 |
| (v_5) | ⬮ | (v_4\xrightarrow{D}v_5) | -2 | -13 | -9/2 |
| (v_6) | ⬯ | (v_5\xrightarrow{S}v_6) | -1 | -12 | -5 |
| (v_7) | ⬯ | (v_6\xrightarrow{D}v_7) | 0 | -10 | -5 |
| (v_{12}) | ⬯ | (v_1\xrightarrow{D}v_{12}) | -5 | -17 | -7/2 |
| (v_{11}) | ⬮ | (v_{12}\xrightarrow{S}v_{11}) | -4 | -16 | -4 |
| (v_{10}) | ⬮ | (v_{11}\xrightarrow{D}v_{10}) | -3 | -14 | -4 |
| (v_9) | ⬮ | (v_{10}\xrightarrow{S}v_9) | -2 | -13 | -9/2 |
| (v_8) | ⬮ | (v_9\xrightarrow{D}v_8) | -1 | -11 | -9/2 |

### Verificação de consistência

Os dois ramos chegam ao mesmo nó (v_7) com a mesma graduação:
[
(h(v_7),q(v_7))=(0,-10).
]
Logo, a propagação é consistente nas duas rotas. Isso também verifica o grau total acumulado em cada ramo: cada ramo contém três setas (S) e três setas (D), portanto (h) aumenta em 6 e (q) aumenta em (3+6=9), levando de ((-6,-19)) a ((0,-10)).

## As outras três cópias

As cadeias têm a mesma sequência de idempotentes e morfismos. Assim, os graus relativos calculados acima são os mesmos; muda apenas o deslocamento global. Para um deslocamento inicial ((\Delta h,\Delta q)), cada nó recebe exatamente esse deslocamento e (delta) muda por (Delta q/2-\Delta h).

| Componente | Graduação inicial | Deslocamento em relação à componente 2 | (delta) inicial |
|---|---:|---:|---:|
| 2 | ((-6,-19)) | ((0,0)) | (-7/2) |
| 3 | ((-10,-25)) | ((-4,-6)) | (-5/2) |
| 4 | ((-13,-29)) | ((-7,-10)) | (-3/2) |
| 5 | ((-12,-27)) | ((-6,-8)) | (-3/2) |

Os deslocamentos são constantes em todos os nós de cada componente. Portanto, as quatro cópias possuem a mesma estrutura graduada relativa, mas não a mesma graduação absoluta.

## O que foi estabelecido — e o que não foi

**Estabelecido a partir da saída publicada e das regras da álgebra:**

1. a cadeia tem 12 nós geradores;
2. a orientação correta forma dois ramos dirigidos com extremidades comuns;
3. a graduação ((h,q,delta)) dos 12 geradores da componente 2 é a tabela acima;
4. as duas rotas até o nó comum concordam;
5. as demais três componentes têm a mesma graduação relativa, com shifts globais distintos.

**Ainda não estabelecido:**

- a identificação geométrica individual dos 12 geradores com interseções específicas dos dois arcos parametrizadores;
- os domínios geométricos que realizam cada seta (S) ou (D);
- a aplicação induzida de (D_0) nesses geradores;
- a equivalência graduada entre a estrutura antes e depois de (D_0), ou seu shift absoluto.

Em particular, esta decodificação algébrica não prova a invariância bigraduada sob o Dehn twist. Ela fornece agora a graduação completa de referência necessária para testar essa ação sem inferir graus a partir apenas da figura.

## Referências

- kht++, página computacional do exemplo (3_1): https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html
- kht++, documentação de saída: https://github.com/cbz20/khtpp/blob/main/docs/Output.md
- Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, Math. Ann. 389 (2024), DOI: https://doi.org/10.1007/s00208-023-02697-5
