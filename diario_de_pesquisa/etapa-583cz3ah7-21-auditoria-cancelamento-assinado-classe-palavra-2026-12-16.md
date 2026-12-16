# Etapa 583-CZ.3-AH.7.21 — auditoria do cancelamento assinado classe–palavra D8

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação, artefato e CI pendentes.

## Motivação

AH.7.20 mostrou que os termos cruzados classe–palavra (K_{jwh}) podem ser negativos, embora a soma por classe (K_{jh}=\sum_w K_{jwh}) seja KL não negativa e a soma por palavra (K_{wh}=\sum_j K_{jwh}) também seja não negativa. No agregado global, as parcelas positivas somam 0,27769841821770963 bits e as negativas −0,03430883058025322 bits, produzindo 0,24338958763745638 bits.

A próxima pergunta é quantitativa: onde ocorre o cancelamento assinado, quais classes e palavras o concentram e quanto da massa positiva é compensado antes de chegar às marginais não negativas?

## Definições

Para cada classe exata (j), palavra D8 (w), holonomia (h), e estrato (g\in\{global,G_+,G_0\}), usar os termos assinados homologados em AH.7.20:

[
K_{jw h}^{(g)}.
]

Separar por classe e holonomia:

[
P_{jh}^{(g)}=\sum_w\max(K_{jwh}^{(g)},0),\qquad
N_{jh}^{(g)}=\sum_w\min(K_{jwh}^{(g)},0),
]
[
L_{jh}^{(g)}=P_{jh}^{(g)}+N_{jh}^{(g)}=K_{jh}^{(g)}\geq0.
]

Quando (P_{jh}^{(g)}>0), definir a fração de cancelamento:
[
\rho_{jh}^{(g)}=\frac{-N_{jh}^{(g)}}{P_{jh}^{(g)}}\in[0,1].
]
Se (P=0), registrar ρ como null, não zero.

Para cada palavra:
[
P_{wh}^{(g)}=\sum_j\max(K_{jwh}^{(g)},0),\quad
N_{wh}^{(g)}=\sum_j\min(K_{jwh}^{(g)},0),\quad
L_{wh}^{(g)}=P_{wh}^{(g)}+N_{wh}^{(g)}=K_{wh}^{(g)}\geq0.
]
A fração de cancelamento por palavra é (-N/P) quando (P>0).

Para comparações globais entre holonomias, ponderar cada parcela por (p(h)=N_h/\sum_{h'}N_{h'}) antes de somar. Nunca somar diretamente contribuições condicionais de holonomias com massas diferentes.

## Relatórios obrigatórios

1. Tabelas classe × holonomia × estrato com (P,N,L,\rho), ordenadas separadamente por massa cancelada absoluta e fração cancelada.
2. Tabelas palavra × holonomia × estrato com os mesmos quatro valores; verificar (L_{wh}\geq0).
3. Decomposição ponderada global por classe e palavra, mantendo o sinal de cada parcela antes da agregação.
4. Identificação dos pares classe–palavra responsáveis pelos maiores termos negativos e dos termos positivos que os compensam, sem transformar ranking em alegação topológica.
5. Comparação entre (G_+) e (G_0), respeitando que são subconjuntos aninhados do universo e não amostras independentes.
6. Distribuição das frações ρ entre classes com (P>0), incluindo mediana, quantis e número de classes com cancelamento estritamente positivo.
7. Matriz de auditoria que reconcilia soma por palavras, por classes, por holonomia e ponderação global.

## Fontes fixas e controles

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- AH.7.8: run 49905354852, artifact 17049086470, JSON SHA-256 `ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b`.
- AH.7.18: run 49912713256, artifact 17052996168, JSON SHA-256 `840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0`.
- AH.7.19: run 49913330765, artifact 17052701005, JSON SHA-256 `e8a6ee919a6bfa41c5ea337c1901a4f0f9a5667adbb2b01ff0488ee3a6c256ca`.
- AH.7.20: run 49914222969, artifact 17052946470, JSON SHA-256 `22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8`.

Requisitos numéricos:
- 30 palavras D8; 25 classes com caminhos; estratos com 12 classes em (G_+) e 10 em (G_0), conforme AH.7.20.
- Reconciliar (P+N=L) em cada linha e as marginais com AH.7.20 a tolerância absoluta de (10^{-12}) bits.
- Confirmar (\sum_j L_{jwh}=L_{wh}\), (\sum_w L_{jwh}=L_{jh}\), e as somas de classe/palavra contra (I(W;C\mid H=h)).
- Para agregação global, aplicar a ponderação de holonomia a (P,N,L) separadamente; verificar que o resultado recompõe a MI global.
- Testes sintéticos: cancelamento parcial; cancelamento nulo; (P=0); classe com (L=0) e parcelas não nulas; termos negativos entre classes com marginal de palavra não negativa; duas holonomias com massas diferentes; estratos aninhados.
- Não arredondar antes das reconciliações; zero estrutural distinto de valor ausente.

## Limites interpretativos

Esta etapa mede cancelamento na decomposição algébrica finita já definida. Não mede estabilidade topológica, não estabelece causalidade, significância estatística ou inferência IID, e não transforma classes de isomorfismo do grafo rotulado em classes de isotopia de enlaces. Qualquer padrão será descrito como propriedade deste censo e desta representação.

## Critério de homologação

AH.7.21 só poderá ser homologada após implementação reproduzível, testes sintéticos, hashes dos cinco artefatos de entrada, reconciliação integral dentro de (10^{-12}) bits, inspeção do JSON final e CI aprovada. Até lá, os resultados numéricos permanecem pendentes.
