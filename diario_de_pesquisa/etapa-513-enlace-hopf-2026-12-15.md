# Etapa 513 — enlace de Hopf — 15/12/2026

## Objetivo e apresentação

O enlace de Hopf positivo é representado pelo fecho da trança de dois fios
[
\widehat{\sigma_1^2}.
]
A permutação de fecho é a identidade, portanto há duas componentes. O diagrama esquemático está em `diagramas/hopf-link.svg`.

## Número de ligação

Os dois cruzamentos são positivos e ocorrem entre as duas componentes distintas. Pela convenção usual,
[
\operatorname{lk}(K_1,K_2)=\frac12\sum \operatorname{sgn}(c)=\frac12(1+1)=+1.
]
Isso distingue o Hopf positivo do unlink de duas componentes, cujo número de ligação é zero.

## Polinômio de Alexander multivariável

O exterior do enlace de Hopf é homeomorfo a (T^2\times I). Seu recobrimento abeliano universal é (\mathbb R^2\times I), que é contrátil. Portanto, o módulo de Alexander (H_1) desse recobrimento é nulo e seu polinômio de ordem é a unidade:
[
\Delta_{H}(x,y)=1
]
até as unidades usuais do anel de Laurent. A matriz celular levantada do toro tem
[
d_1=(x-1\quad y-1),\qquad
d_2=\begin{pmatrix}1-y\\x-1\end{pmatrix},
]
com (d_1d_2=0); sobre o anel de Laurent, o núcleo de (d_1) é gerado por ((1-y,x-1)), imagem de (d_2). O verificador confere a composição e documenta a identificação do módulo.

## Polinômio de Jones

Convenção herdada das Etapas 460 e 503:
[
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
]
Para o fecho de (\sigma_1^2), (w=2) e o colchete é
[
\langle D\rangle=-A^4-A^{-4}.
]
Logo,
[
\boxed{V_H(q)=-q^{1/2}-q^{5/2}.}
]
O resultado coincide com o caso Hopf positivo da comparação da Etapa 503, que usa o motor de soma de estados da Etapa 460.

## Comparação com o unlink

Para o unlink de duas componentes,
[
V_{U_2}(q)=-(q^{1/2}+q^{-1/2}),
]
e (\operatorname{lk}=0). Assim, os dois exemplos são distinguidos tanto pelo número de ligação quanto pelo polinômio de Jones.

## Limites

A etapa calcula invariantes para a apresentação de trança fixada. O Jones não é completo e igualdade de polinômios não classifica enlaces em geral. O cálculo do Jones reutiliza o motor anterior, não é implementação independente. O polinômio de Alexander é apresentado na convenção multivariável, até unidades; não confundir com especializações de uma variável.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, para grupos, exteriores e polinômios de Alexander.
- C. C. Adams, *The Knot Book*, para enlaces e números de ligação.
- L. H. Kauffman, *On Knots*, para o colchete e Jones.

Referências preliminares, com edição/paginação a conferir antes de citações formais. Nenhuma alegação de originalidade ou prioridade.

## Homologação

Aguardar CI; a etapa só será marcada como homologada após execução aprovada.

## Auditoria da primeira execução

A primeira execução da CI (`49606672377`) falhou na asserção estrutural da matriz simbólica: SymPy não reduziu automaticamente a expressão de (d_1d_2) à forma canônica zero. A inspeção do log localizou a falha exclusivamente nessa comparação; a expressão matemática é identicamente nula. O verificador foi corrigido para comparar a expansão exata do elemento da matriz. A reexecução da CI após essa correção ainda precisa ser confirmada; portanto, esta etapa permanece **não homologada** até que o novo job conclua com sucesso.

## Homologação posterior

A reexecução GitHub Actions `49606837485` (tentativa 5) terminou com **success**. O job `verify` (`152764989740`) concluiu todos os passos, incluindo a verificação dos invariantes do enlace de Hopf. A correção da comparação simbólica exata foi validada. Etapa 513 homologada no escopo documentado.
