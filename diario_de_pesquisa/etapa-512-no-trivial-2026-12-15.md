# Etapa 512 — o nó trivial (unknot) — 15/12/2026

## Objetivo

Estudar o nó trivial como primeiro exemplo de diagrama regular, simplificação por Reidemeister I e avaliação de invariantes clássicos.

## Diagramas

`diagramas/unknot-reidemeister-I.svg` apresenta:
- o círculo simples, diagrama com um componente e nenhum cruzamento;
- uma representação esquemática com uma torção local, removível por um movimento RI.

O desenho da torção é ilustrativo e não pretende fixar sinal de cruzamento. A equivalência é a aplicação local do movimento RI, não uma inferência feita apenas pela aparência do SVG.

## Invariantes do nó trivial

**Alexander.** Uma superfície de Seifert para o unknot é um disco. Seu primeiro grupo de homologia é nulo, de modo que a matriz de Seifert é a matriz vazia. Com a convenção de determinante da matriz vazia igual a 1, obtemos
[
\Delta_{U}(t)=1
]
na normalização simétrica.

**Jones.** Para o diagrama sem cruzamentos de uma única componente, o colchete de Kauffman normalizado tem valor 1; como o writhe é zero, a normalização de Jones também dá
[
V_U(q)=1.
]
Aqui (q) representa a variável da convenção escolhida; a expressão constante 1 não depende da troca usual (q\leftrightarrow q^{-1}).

## Comparação com o trevo

Na normalização simétrica usual, o polinômio de Alexander do trevo é (t^{-1}-1+t), distinto de 1. Isso separa o trevo do unknot. A comparação não implica que Alexander classifique todos os nós: há nós não triviais com polinômio de Alexander igual a 1.

Não incluímos nesta etapa um cálculo independente completo do Jones do trevo; ele requer fixar explicitamente a convenção de variável e orientação do diagrama.

## Verificador

`scripts/unknot_stage512.py` verifica os casos-base exatos: determinante da matriz de Seifert vazia, uma componente, zero cruzamentos, writhe zero e valores normalizados 1. É um verificador de caso-base, não um parser de diagramas nem um motor geral de cálculo de invariantes.

## Bibliografia preliminar

- C. C. Adams, *The Knot Book*, introdução aos nós e invariantes.
- D. Rolfsen, *Knots and Links*, capítulos iniciais.
- L. H. Kauffman, *On Knots*, para o colchete e o polinômio de Jones.

Referências preliminares; conferir edição e paginação antes de citações formais. Nenhuma alegação de originalidade ou prioridade. Estudo em andamento.

## Homologação

Aguardar CI; somente após execução aprovada a etapa será marcada como homologada.

## Resultado e homologação

A execução GitHub Actions `49606427621` terminou com **success**; job `verify` (`152763507628`) aprovado. O verificador confirmou:
- determinante da matriz de Seifert vazia igual a 1;
- polinômio de Alexander normalizado do unknot igual a 1;
- caso-base do colchete/Jones para uma única circunferência sem cruzamentos igual a 1;
- writhe zero e zero cruzamentos no diagrama mínimo.

Etapa 512 homologada no escopo de casos-base descrito. O workflow não realiza leitura automática do SVG nem calcula invariantes de diagramas arbitrários.
