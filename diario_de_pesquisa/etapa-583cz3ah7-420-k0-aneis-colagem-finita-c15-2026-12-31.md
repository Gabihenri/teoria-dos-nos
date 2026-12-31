# Etapa 583-CZ.3-AH.7.420 — grupos K₀ dos anéis finitos de colagem em C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo e controle de sequência

Esta etapa continua a análise dos pullbacks de C15 registrada na etapa 408. O índice contém etapas AH.7.419 e anteriores; por isso, para evitar reutilizar o identificador AH.7.409 já atribuído a outra investigação, esta continuação recebe o identificador global AH.7.420. Não repetimos fatorações, resultantes nem os grupos K₁ já calculados.

O objetivo limitado é determinar K₀ dos três anéis finitos de colagem e explicitar o que isso permite — e o que não permite — concluir sobre as aplicações de fronteira.

## 2. Lema: K₀ de um corpo

Se \(F\) é um corpo, todo módulo projetivo finitamente gerado sobre \(F\) é um espaço vetorial de dimensão finita. A dimensão induz um isomorfismo
\[
K_0(F)\cong\mathbb Z.
\]
Para um produto finito de corpos, projetivos e grupos K₀ se decompõem componente a componente:
\[
K_0(F_1\times\cdots\times F_s)\cong\mathbb Z^s.
\]

## 3. Primeiro anel de colagem

Da etapa 407–408,
\[
C_0=\mathbb F_3[t]/(t^5-1)\cong\mathbb F_3\times\mathbb F_{81}.
\]
Portanto,
\[
\boxed{K_0(C_0)\cong\mathbb Z\oplus\mathbb Z.}
\]
As duas coordenadas são os postos sobre os dois fatores de corpo. Em particular, o grupo K₀ do anel de colagem não é finito, embora o próprio anel seja finito.

A sequência de Mayer–Vietoris do quadrado externo contém
\[
K_1(A)\oplus K_1(B)\longrightarrow K_1(C_0)
\xrightarrow{\partial_0}K_0(R)
\longrightarrow K_0(A)\oplus K_0(B)
\xrightarrow{\rho_0} \mathbb Z^2.
\]
A exatidão identifica
\[
\operatorname{im}(\partial_0)
=\ker\!\left(K_0(R)\to K_0(A)\oplus K_0(B)\right),
\]
e
\[
\operatorname{im}\!\left(K_0(A)\oplus K_0(B)\to K_0(C_0)\right)
=\ker(\text{mapa seguinte}).
\]
Mas não determina \(\partial_0\) nem \(K_0(R)\) sem conhecer os mapas de redução e os grupos dos blocos.

## 4. Segundo e terceiro anéis de colagem

Para a colagem interna do bloco A, o anel é \(\mathbb F_5\). Logo
\[
\boxed{K_0(\mathbb F_5)\cong\mathbb Z.}
\]
Para a colagem interna do bloco B, o anel é \(\mathbb F_{25}\). Logo
\[
\boxed{K_0(\mathbb F_{25})\cong\mathbb Z.}
\]
Assim, os três grupos K₀ dos anéis finitos de colagem são
\[
K_0(C_0)\cong\mathbb Z^2,\qquad
K_0(C_1)\cong\mathbb Z,\qquad
K_0(C_2)\cong\mathbb Z.
\]

Nas sequências dos quadrados internos, os termos finais conhecidos são, respectivamente, \(\mathbb Z\) e \(\mathbb Z\). Isso fornece os alvos dos mapas de posto, mas não calcula as aplicações
\[
K_0(A_{\mathrm{esq}})\oplus K_0(A_{\mathrm{dir}})
\longrightarrow \mathbb Z
\]
nem as fronteiras anteriores.

## 5. Limites e correção de inferências

Não se pode substituir \(K_0(A)\) ou \(K_0(B)\) por \(\mathbb Z\) sem prova. Os blocos integrais são ordens/pullbacks, não necessariamente corpos nem anéis de inteiros maximais. A fórmula \(K_0(\mathcal O_K)\cong\mathbb Z\oplus\mathrm{Cl}(\mathcal O_K)\), válida para anéis de inteiros de corpos de números, não se aplica automaticamente a essas ordens.

Também não se pode inferir que as fronteiras \(K_1(C_i)\to K_0(P_i)\) sejam nulas, injetivas ou sobrejetivas apenas porque os grupos K₀ dos anéis finitos de colagem foram identificados.

Portanto, esta etapa **não** calcula \(K_0(R)\), \(K_1(R)\) ou \(\operatorname{Wh}(C_{15})\), e não decide a classe de Whitehead de \(F_3^{(4)}\).

## 6. Verificação e classificação

A identificação de \(K_0\) usa somente a classificação de projetivos finitamente gerados sobre corpos e a decomposição de módulos sobre produtos finitos de anéis. Não foi necessário executar novo código: são consequências algébricas diretas dos anéis finitos já fatorados e identificados nas etapas anteriores. Nenhuma CI remota foi executada.

**Resultado:** cálculo teórico exato dos três grupos K₀ dos anéis de colagem; mapas de redução e de fronteira permanecem por determinar.

## 7. Próxima lacuna

O próximo passo é examinar os mapas de redução em K₀ dos blocos integrais, começando por separar os mapas de posto das possíveis contribuições de classes de projetivos. Não se deve calcular class numbers ou declarar \(K_0\) dos blocos sem identificar primeiro os anéis exatos e as hipóteses aplicáveis.
