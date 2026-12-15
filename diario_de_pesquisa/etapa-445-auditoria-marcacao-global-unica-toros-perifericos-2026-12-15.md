# Etapa 445 — auditoria de marcação global única dos toros periféricos — 15/12/2026

## Motivação
As três componentes da fronteira pertencem ao mesmo núcleo compacto. Portanto, a comparação simultânea de seus subgrupos periféricos com uma única apresentação de Wirtinger deve usar uma única isomorfia global.

A Etapa 439 aplicou a marcação cíclica `component_markings[j]` separadamente a cada toro, escolhendo `j` conforme o meridiano homológico esperado. Essas três marcações são alternativas algébricas da simetria cíclica, não uma única identificação global simultânea. Esta etapa audita a comparação sob a marcação fixa `component_markings['1']`.

## Procedimento
1. Reutilizar as palavras baseadas da Etapa 438 e as 670 eliminações de Tietze replayadas na Etapa 439.
2. Aplicar a mesma transformação `phi) da marcação 1 a todos os seis laços.
3. Preservar a correspondência homológica já estabelecida: fronteira 1 ↔ (m_2), fronteira 2 ↔ (m_1), fronteira 3 ↔ (m_3).
4. Comparar meridianos e longitudes com os candidatos correspondentes na apresentação fixa.
5. Repetir a busca limitada de conjugadores até comprimento 6 e testar os comutadores baseados com as regras de Dehn derivadas dos três relatores.

## Critério de validade
A aplicação da mesma `phi) aos seis laços é o controle essencial desta auditoria. Uma redução Dehn a vazio fornece certificado positivo; ausência de redução ou de conjugador limitado permanece inconclusiva.

## Resultados verificados
- CI aprovada: run [49534322791](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49534184501), job `verify-stage445` (ID `152506508000`).
- A marcação única `component_markings['1']) aplicada aos seis laços preserva as abelianizações esperadas: fronteira 1 tem meridiano homológico (m_2), fronteira 2 (m_1), fronteira 3 (m_3); as três longitudes têm classe zero.
- **Novo certificado positivo:** a longitude baseada da fronteira 1 é conjugada, no grupo apresentado, à inversa da longitude preferencial candidata de (m_2). Um conjugador verificado é
  [
  q=m_3m_1^{-1}m_3^{-1}m_1m_2^{-1},
  ]
  e o verificador confirma por redução livre exata que
  [
  q\,\lambda_2^{-1}\,q^{-1}\,w^{-1}=1,
  ]
  onde (w) é a palavra longitudinal baseada da fronteira 1 sob a marcação global fixa. A redução não precisou usar regras de Dehn.
- Fronteira 2: o meridiano baseado é exatamente (m_1) (conjugador vazio), resultado já conhecido.
- Fronteiras 1 e 3: a busca limitada não encontrou conjugadores para os meridianos. Para as longitudes, não encontrou certificados adicionais além do caso positivo acima.
- Os três comutadores baseados não foram reduzidos a vazio pelo redutor de Dehn; isso permanece inconclusivo, não uma falha de comutação.

## Auditoria da marcação
A Etapa 439 aplicou uma marcação cíclica diferente a cada toro. Isso fornece comparações locais sob marcações alternativas, mas não constitui uma única identificação global simultânea dos três toros com a apresentação de Wirtinger. A presente etapa fixa a marcação 1 em todos os seis laços. O certificado positivo da longitude da fronteira 1 aparece nessa comparação global consistente.

**Status:** verificado. Um dos três pares longitudinais já tem identificação não abeliana positiva (até conjugação e inversão de orientação); a identificação completa dos três pares continua aberta.

## Limites
A auditoria não prova completude do redutor de Dehn, não decide conjugação geral e não fornece ainda diagramas de van Kampen para os comutadores dos toros. Não constrói isotopia ambiente nem homeomorfismo entre a triangulação e um diagrama.

**Status:** verificado.
