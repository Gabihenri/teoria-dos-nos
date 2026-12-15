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

## Resultados
Aguardando execução da CI. Nenhum resultado é antecipado.

## Limites
A auditoria não prova completude do redutor de Dehn, não decide conjugação geral e não fornece ainda diagramas de van Kampen para os comutadores dos toros. Não constrói isotopia ambiente nem homeomorfismo entre a triangulação e um diagrama.

**Status:** aguardando CI.
