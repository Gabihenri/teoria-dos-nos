# Etapa 421 — auditoria da simetria cíclica e transporte algébrico periférico — 15/12/2026

## Ponto de partida

A Etapa 329 fornece uma isomorfia explícita entre a apresentação reduzida e a apresentação de Wirtinger do enlace de Borromean. Sob essa marcação algébrica, o meridiano do toro periférico já transportado é (m_1), e a longitude preferencial do componente 1 é registrada como
\[
\lambda_1=m_3^{-1}m_2m_3m_2^{-1}.
\]
A longitude que chega pela construção semissimplicial é a inversa dessa palavra, devido à convenção de orientação registrada anteriormente.

A auditoria da Etapa 421 pergunta se a simetria cíclica visível na apresentação permite transportar esse par para os rótulos 2 e 3.

## Cálculo

Foram testadas as duas permutações cíclicas:
\[
\rho:m_1\mapsto m_2,\quad m_2\mapsto m_3,\quad m_3\mapsto m_1,
\]
e \(\rho^2\), além da identidade.

Em cada caso, substituímos as imagens nos três relatores de Wirtinger e comparamos cada palavra com os relatores definidores e seus inversos, admitindo conjugação cíclica. O critério exige correspondência bijetiva entre os três relatores. Também verificamos explicitamente que cada permutação possui a permutação inversa correspondente.

## Resultado

As três ações preservam bijetivamente o conjunto dos três relatores, até conjugação cíclica e inversão. Portanto, são automorfismos explícitos da apresentação de Wirtinger. A CI executou o verificador e o passo matemático terminou com sucesso: 3/3 ações preservam os relatores e 3/3 inversas foram verificadas.

A primeira execução passou no passo matemático (3/3 ações e 3/3 inversas), mas falhou no push automático do certificado por rejeição non-fast-forward: o certificado já havia sido publicado diretamente. A segunda execução voltou a passar no passo matemático, mas falhou numa comparação textual rígida do JSON, porque a serialização ordenada pelo verificador difere da ordem do arquivo publicado. O workflow foi corrigido para executar apenas o verificador, sem push e sem comparação textual de formatação. A API ainda não retornou uma terceira execução; portanto, a CI global permanece não confirmada.

A longitude preferencial registrada para o primeiro rótulo é transportada para as palavras:
\[
\lambda_1=m_3^{-1}m_2m_3m_2^{-1},
\]
\[
\lambda_2=m_1^{-1}m_3m_1m_3^{-1},
\]
\[
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.
\]
Assim, obtemos três pares periféricos **algébricos candidatos**:
\[
(m_1,\lambda_1),\quad(m_2,\lambda_2),\quad(m_3,\lambda_3).
\]

## Interpretação e limite

O resultado decorre da simetria cíclica da apresentação. Ele não demonstra que os pares 2 e 3 são as imagens dos toros periféricos geométricos correspondentes na triangulação semissimplicial. Apenas o primeiro toro tem transporte geométrico marcado certificado no estado atual do repositório.

Também não foi verificada independentemente, para os componentes 2 e 3, a normalização geométrica da longitude preferencial pela condição de linking zero. Essa conclusão exigiria identificar os cusp tori, suas orientações e caminhos de base de modo compatível.

## Arquivos

- Verificador: `scripts/borromean_stage421_cyclic_peripheral_symmetry.py`.
- Certificado: `certificados/borromean_stage421_cyclic_peripheral_symmetry.json`.
- Fonte da apresentação e do par marcado: certificado da Etapa 329.
- Workflow: `.github/workflows/borromean-stage421.yml`.

**Classificação:** automorfismos algébricos explícitos por simetria cíclica e transporte de um par periférico marcado para dois pares candidatos. A identificação geométrica independente dos outros dois toros periféricos permanece em aberto.
