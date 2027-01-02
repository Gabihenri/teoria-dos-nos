# Auditoria visual do Volume I — capítulos 27–28

Data: 02/01/2027  
PDF inspecionado: artefato `volume-I-latex-proof` da CI `53250455805`  
Commit do PDF: `fe7d1febdd5f2562116c5bac629b313b32451123`  
Arquivo: `latex/volume-I/main.pdf` — 135 páginas, 468 × 684 pt.

## Confirmação de conteúdo

O texto extraído do PDF confirma:
- Capítulo 27, “Bass Character Determinants and Their Real Unit Lattice”, início na página física 123 e conteúdo nas páginas 124–128 (paginação impressa 109–114).
- Capítulo 28, “The Cyclotomic Milnor Square for Z[C7]”, início na página física 129 e conteúdo nas páginas 130–132 (paginação impressa 115–118).
- Ambos os capítulos estão efetivamente incluídos no PDF do commit acima.

## Inspeção visual

Foram renderizadas e inspecionadas as páginas físicas 123–133.

### Capítulo 27
- Página de abertura com título e seção inicial bem hierarquizados.
- Equações de avaliação, normas relativas e matrizes de determinantes legíveis.
- Quebras de seção e continuidade entre páginas adequadas.
- A página física 128 (página impressa 114) está quase vazia, com cabeçalho corrente. Parece ser uma página de separação associada ao comportamento `openright`; não há conteúdo cortado, mas recomenda-se revisar se o cabeçalho deve ser suprimido em páginas em branco intencionais.

### Capítulo 28
- Página de abertura e diagrama do quadrado cartesiano legíveis.
- Sequência de Mayer–Vietoris, reduções residuais e equações visíveis sem sobreposição.
- A tabela/conteúdo final está organizado e não há corte aparente de texto.
- A bibliografia inicia na página física 133, separada do corpo do capítulo.

**Classificação visual: APROVADO COM OBSERVAÇÃO EDITORIAL.** Não foram encontrados cortes de equações, sobreposição ou texto fora das margens nas páginas inspecionadas. A página quase vazia 128 requer apenas confirmação editorial da regra de página em branco.

## Log e fontes

- PDF: 135 páginas.
- Fontes listadas por `pdffonts`: incorporadas.
- PDF marcado: `Tagged: no`; acessibilidade estrutural continua pendente.
- Um `Overfull \\hbox` de 0,31857 pt permanece no log, na linha 14 do contexto LaTeX que produz a página física 85. É residual e não pertence aos capítulos 27–28.
- Há diversos `Underfull \\vbox` e alguns `Underfull \\hbox`; devem ser avaliados visualmente caso a caso, sem supressão global.
- Não foram encontrados avisos de referências ou citações indefinidas na verificação do log.

## Limite de validade

Este PDF é do commit anterior à integração do Capítulo 29. Ele valida visualmente os capítulos 27 e 28, mas não valida o Capítulo 29. A CI do commit posterior precisa produzir seu próprio artefato.

Ressalvas científicas: AH.854 permanece não homologada; C15 e (Wh(C_{15})) permanecem em aberto; o índice 6 do Capítulo 29 refere-se apenas ao subgrupo gerado pelas duas unidades Bass e depende das entradas teóricas citadas; a torção de uma equivalência celular específica continua não calculada; o manuscrito não está submetido.
