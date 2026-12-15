# Etapa 505 — quadrado cup de Alexander–Whitney da cochain meridiana global — 15/12/2026

## Objetivo
Sair da conclusão topológica abstrata de que os produtos cup triviais de grau um se anulam e realizar um primeiro cálculo de cochains no modelo semissimplicial compacto já auditado.

## Entrada geométrica e cochain
A entrada é a cochain integral global \(U\) da Etapa 280, com 800 coeficientes em arestas, cuja restrição periférica é a cochain meridiana prescrita. A auditoria independente anterior verificou \(\delta U=0\) nas 1.248 faces. A cúspide strand ainda não foi identificada com um rótulo \(m_i\) específico; esta etapa preserva essa limitação.

## Método
No modelo semissimplicial, usamos a diagonal de Alexander–Whitney. Para cada 2-simplexo representado por \([v_0,v_1,v_2]\), calculamos
\[
\(U\smile U\)([v_0,v_1,v_2])
=U([v_0,v_1])\,U([v_1,v_2]).
\]
Em seguida verificamos diretamente que o cobordo do 2-cociclo resultante se anula nos 576 tetraedros. O sistema integral de cobordo é então resolvido exatamente sobre \(\mathbb Q\) para procurar uma cochain \(P\) com \(\delta P=U\smile U\).

## Escopo e interpretação
O cálculo trata apenas do quadrado de uma cochain meridiana global já certificada. Não fornece os produtos mistos de três classes meridianas distintas e não constrói o sistema definidor do produto triplo de Massey. Se a solução canônica sobre \(\mathbb Q\) não for integral, isso não será interpretado como obstrução à existência de uma primitiva integral; apenas registrará que a escolha de parâmetros livres precisa de refinamento na rede inteira.

## Arquivos e reprodutibilidade
- Script: \`scripts/borromean_stage505_aw_cup_square.py\`
- Certificado: \`certificados/borromean_stage505_aw_cup_square.json\`
- Workflow: \`.github/workflows/borromean-stage505.yml\`

Status inicial: aguardando CI. Nenhuma alegação de construção do produto triplo de Massey é feita nesta etapa.

## Resultado e homologação
A execução GitHub Actions `49600955598` terminou com `success`. O cálculo verificou:
- a cochain global \(U\) é cociclo integral com 800 coeficientes;
- o quadrado de Alexander–Whitney \(U\smile U\) tem **todos os 1.248 coeficientes iguais a zero**, não apenas classe cohomológica nula;
- o cobordo do quadrado foi verificado nos 576 tetraedros;
- o sistema exato \(\delta P=U\smile U\) admite a solução integral \(P=0\), com denominador comum 1 e resíduo identicamente zero.

Artefato: `borromean-stage505-aw-cup-square`, ID 16907789454. SHA-256 do ZIP: `f4e206c8300b7c11d528c2d1bc31639eafb2e0029f9ff5fac34278c1eca97dbb`. SHA-256 do JSON extraído: `3178098ac868914ec6f5b02348dcccae16033a5f6ea83c57830f733347d3076b`.

O certificado está preservado em `certificados/borromean_stage505_aw_cup_square.json`. Este resultado é um cálculo de produto próprio de uma única classe meridiana; não fornece os produtos mistos nem o sistema definidor de Massey.
