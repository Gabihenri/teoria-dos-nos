# Etapa 424 — abelianização e imagens homológicas dos pares periféricos candidatos — 15/12/2026

## Objetivo

Usar a apresentação de Wirtinger certificada na Etapa 329 e os três pares algébricos candidatos da Etapa 421 para calcular as imagens em primeira homologia. Esta é uma auditoria algébrica: não substitui a inclusão geométrica dos toros periféricos no núcleo compacto.

## Cálculo da abelianização

Para a apresentação com geradores (m_1,m_2,m_3) e relatores (R_1,R_2,R_3), a matriz de somas de expoentes é

\[
E=\begin{pmatrix}
0&0&0\\
0&0&0\\
0&0&0
\end{pmatrix}.
\]

Logo
\[
H_1(G;\mathbb Z)\cong G_{ab}\cong\mathbb Z^3,
\]
com classes ([m_1],[m_2],[m_3]) formando a base padrão.

## Imagens dos pares candidatos

A Etapa 421 forneceu os pares:
- componente algébrico 1: ((m_1, m_3^{-1}m_2m_3m_2^{-1}));
- componente algébrico 2: ((m_2, m_1^{-1}m_3m_1m_3^{-1}));
- componente algébrico 3: ((m_3, m_2^{-1}m_1m_2m_1^{-1})).

A soma de expoentes de cada meridiano é, respectivamente, (e_1,e_2,e_3). A soma de expoentes de cada longitude candidata é ((0,0,0)). Portanto:
\[
[m_i]=e_i,\qquad [\lambda_i^{alg}]=0\quad(i=1,2,3).
\]

Cada classe meridiana é primitiva na rede (mathbb Z^3), e cada longitude candidata é nula em (H_1).

## Verificação computacional e CI

A aritmética inteira foi reproduzida independentemente: as três linhas da matriz de expoentes são `[0,0,0]`; as imagens dos meridianos são `[1,0,0]`, `[0,1,0]), `[0,0,1]`; e as três imagens de longitude são `[0,0,0]`. O script dedicado está publicado.

**CI:** não foi localizada uma execução GitHub Actions associada aos commits desta etapa até o fechamento do registro. Portanto, a etapa não é rotulada como CI aprovada. A verificação aritmética independente acima não substitui a execução do workflow.

## Interpretação e limite

O resultado coincide com o comportamento homológico esperado para meridianos e longitudes preferenciais de um enlace de três componentes algébrica e par-a-parmente split: meridianos geram os três fatores de (H_1), e longitudes preferenciais são nulas.

Mas a anulação em (H_1) não caracteriza por si só a longitude preferencial: outras inclinações periféricas podem também ser nulas em homologia. A identificação geométrica exige a inclusão celular de cada toro, ciclos marcados e a normalização independente de linking zero.

Em particular, os pares dos componentes 2 e 3 continuam candidatos algébricos transportados pela simetria da apresentação. Esta etapa não cria caminhos de base nem identifica geometricamente os três toros com (m_1,m_2,m_3).

## Arquivos

- Verificador: `scripts/borromean_stage424_abelianization_peripheral_images.py`.
- Certificado: `certificados/borromean_stage424_abelianization_peripheral_images.json`.
- Workflow: `.github/workflows/borromean-stage424.yml`.

**Classificação:** cálculo exato da abelianização e das imagens homológicas dos pares algébricos candidatos. Não é ainda uma certificação geométrica das bases periféricas.
