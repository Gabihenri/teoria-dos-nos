# AH.7.609 — proveniência da fonte e delimitação do material gráfico G2

**Data:** 17/12/2026  
**Objeto:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1.  
**Pergunta:** há uma fonte de figura de maior fidelidade que permita transcrever independentemente os dois discos R3 de G2?

## 1. Novos pontos confirmados

A página bibliográfica do artigo confirma a versão v1 e a identificação dos autores. Uma página de metadados secundária indexa o comentário editorial da submissão como:
- texto principal: 54 páginas;
- lemas auxiliares e provas: 7 páginas;
- figuras: 17 painéis.

Essa descrição sugere que o material gráfico pode ter sido organizado como um conjunto de painéis, mas **não prova** que exista um arquivo vetorial separado disponível publicamente, nem identifica o painel correspondente a G2.

A página alphaXiv consultada fornece uma representação HTML do artigo e imagens de contexto geradas/selecionadas para sua própria síntese. As imagens ali exibidas (Figuras 1–3 da síntese) não são evidência de que os desenhos originais G2 estejam disponíveis em maior resolução. Não foram usadas para transcrever os discos.

## 2. Tentativas de acesso à fonte

Foram tentadas as rotas oficiais:
- `https://arxiv.org/e-print/2606.22410v1`;
- `https://export.arxiv.org/e-print/2606.22410v1`.

Ambas retornaram indisponibilidade de acesso no ambiente de consulta. Isso é uma falha de recuperação da sessão, não uma resposta 404 confirmada. Não foi baixado pacote, não foram inspecionados arquivos internos e não há hash de fonte a registrar.

A página alphaXiv foi aberta e confirma a identidade da versão v1, mas não expõe na página consultada um índice verificável dos arquivos originais da submissão. Logo, formato e resolução dos desenhos G2 permanecem unknown.

## 3. Proveniência — tabela de evidências

| Item | Estado | Consequência |
|---|---|---|
| PDF publicado v1 | Disponível e já consultado nas etapas anteriores | Evidência visual rasterizada atual |
| Identidade da versão v1 | Confirmada em página bibliográfica/alphaXiv | Fixa a versão-alvo |
| Comentário “Figures (17 panels)” | Encontrado em metadado secundário | Indício de material gráfico em painéis, não de formato |
| Pacote e-print v1 | Não recuperado nesta sessão | Sem inspeção de arquivos |
| Arquivo vetorial G2 | unknown | Não se pode alegar sua existência ou ausência |
| Hash do arquivo original de figura | Não disponível | Proveniência binária ainda não estabelecida |
| Transcrição de seis portos por disco | Pendente | Nenhum certificado G2 pode ser submetido |

## 4. Decisão metodológica

Não usar imagens ilustrativas de páginas de síntese, nem reconstruções geradas por OCR/IA, como substituto do desenho original. A única fonte admissível para transcrição visual será:
1. o PDF oficial v1 em resolução preservada; ou
2. um arquivo gráfico original comprovadamente pertencente ao pacote de submissão v1.

Se o pacote vier a ser obtido, o fluxo será:
- preservar o arquivo bruto;
- calcular SHA-256;
- listar nomes, extensões e tamanhos sem modificar os arquivos;
- identificar por referência cruzada no TeX o painel usado na discussão G2;
- extrair/renderizar sem reamostragem e registrar ferramenta/versão;
- manter a figura original intocada e trabalhar em cópias;
- transcrever cada disco separadamente, com coordenadas e evidência por porto.

## 5. Consequência para G2

Esta etapa não acrescenta dados geométricos sobre os portos, incidências ou over/under. Ela melhora a rastreabilidade da busca e evita confundir metadados de uma página secundária com a fonte gráfica original.

O veredito permanece: a descrição textual da operação está documentada; a realização planar local não foi independentemente certificada. G2 não homologada e não refutada.

## 6. Próxima etapa — AH.7.610

A próxima etapa deve examinar diretamente a estrutura das páginas do PDF oficial, com foco em localizar e isolar o painel exato G2 sem alterar sua resolução:
- identificar a página e a região exatas por referência visual;
- verificar se o PDF contém objetos vetoriais extraíveis ou apenas imagens rasterizadas;
- registrar tipo de objeto, bounding box e resolução efetiva, se os dados estiverem disponíveis;
- calcular hash do PDF utilizado;
- se não houver acesso aos objetos internos, registrar essa limitação e não estimar resolução a partir de capturas de tela.

A auditoria dos portos só começa depois de estabelecer qual objeto gráfico está sendo examinado.
