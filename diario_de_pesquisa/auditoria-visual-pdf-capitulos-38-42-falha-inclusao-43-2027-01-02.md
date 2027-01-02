# Auditoria visual parcial do PDF LaTeX — capítulos 38–42 e falha de inclusão do 43

Data: 02/01/2027.
Build: GitHub Actions 53257178599, commit 3cdac5dce15c596743f255d4d0a726bc116f02ce.
Artefato: 18449411897 (`volume-I-latex-proof`).
PDF: 209 páginas; fontes incorporadas; metadado `Tagged: no`.

## Verificação de conteúdo
O PDF contém os capítulos 38–42, páginas físicas 186–206:
- Cap.38: pp.186–188;
- Cap.39: pp.189–193;
- Cap.40: pp.194–197;
- Cap.41: pp.198–200;
- Cap.42: pp.201–206.

**Falha importante:** apesar de o `main.tex` no commit 3cd conter `\include{chapters/ch43-volume-I-synthesis-directions}` e o arquivo-fonte existir nesse commit, o PDF não contém o Capítulo 43. O texto extraído passa do Cap.42 diretamente à Bibliografia (pp.207–208) e ao Índice (p.209). O log não contém entrada de processamento de `ch43`. Logo, o artefato não pode ser apresentado como PDF completo 38–43. Foi feito novo commit `1c8bd7e` com revalidação explícita da inclusão para disparar nova compilação; o resultado dessa execução ainda precisa ser confirmado.

## Inspeção visual
Páginas renderizadas e examinadas: 186, 188, 189, 190, 192, 194, 196, 198, 200, 201, 204, 205 e 206, além de inspeção textual das páginas intermediárias.

- Cap.38: hierarquia e equações legíveis; sem corte evidente nas páginas amostradas.
- Cap.39: abertura, texto e equação de Mayer–Vietoris legíveis; sem colisões aparentes.
- Cap.40: expansão polinomial, equações e caveat C15 legíveis; sem corte aparente.
- Cap.41: fórmulas e listas legíveis. A seção de proveniência tem linhas longas em `\texttt` que chegam muito perto da margem direita; requer revisão tipográfica se a inspeção de alta resolução confirmar extrapolação. Não há evidência de conteúdo perdido no texto extraído.
- Cap.42: abertura e hierarquia legíveis. A tabela da p.205 está excessivamente compacta: palavras quebradas, colunas estreitas e algumas células difíceis de ler. Classificação: **CORRIGIR** antes da aprovação visual. A p.206 é quase toda vazia; deve ser verificado se é verso intencional da paginação ou espaço residual evitável.
- Nenhum desses resultados é aprovação matemática.

## Ressalvas científicas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 não está homologada como auditoria completa. AH.886 permanece homologada apenas no escopo restrito registrado.

## Estado
Auditoria visual parcial concluída. Capítulos 38–40 aprovados visualmente nas páginas amostradas; Cap.41 requer revisão da proveniência; Cap.42 requer correção da tabela. Cap.43 não foi incluído no PDF e permanece sem inspeção visual. PDF/UA não certificado.
