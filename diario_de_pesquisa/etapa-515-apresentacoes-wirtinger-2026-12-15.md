# Etapa 515 — apresentações de Wirtinger — 15/12/2026

## Objetivo

Relacionar diagramas regulares de enlaces às apresentações de grupos por geradores e relações, usando os exemplos do enlace de Hopf e do nó trevo.

## Regra local de Wirtinger

Atribui-se um gerador a cada arco do diagrama, isto é, a cada trecho que não passa por baixo de um cruzamento. Em cada cruzamento, o arco superior determina a conjugação entre os dois arcos inferiores. Conforme a convenção de orientação e a escolha de meridianos, escreve-se uma relação do tipo
[
x_{\mathrm{saída}}=z^{-1}x_{\mathrm{entrada}}z
]
ou a forma com conjugação inversa. As duas convenções são equivalentes se aplicadas consistentemente. O grupo é apresentado pelos geradores dos arcos e por uma relação em cada cruzamento; uma relação redundante pode ser eliminada.

## Hopf

Para o diagrama positivo de Hopf, após identificar os arcos de cada componente e eliminar relações redundantes, obtemos a apresentação
[
\pi_1(S^3\setminus H)=\langle a,b\mid aba^{-1}b^{-1}=1\rangle
\cong\mathbb Z^2.
]
A relação expressa a comutatividade dos meridianos. Ela é compatível com a descrição geométrica do exterior como (T^2\times I), obtida na Etapa 514.

## Nó trevo

Uma apresentação padrão de dois geradores para o grupo do trevo é
[
\pi_1(S^3\setminus 3_1)=\langle x,y\mid xyx=yxy\rangle.
]
Ela é a apresentação de Artin (B_3), equivalente à apresentação clássica (\langle u,v\mid u^2=v^3\rangle) por uma mudança apropriada de geradores. O grupo não é abeliano: por exemplo, as imagens (x=(12)) e (y=(123)) em (S_3) satisfazem a relação de trança e geram (S_3).

## Abelianização

A abelianização de uma apresentação é obtida impondo comutatividade aos geradores e convertendo cada relator em uma relação linear de somas de expoentes.

- Hopf: o comutador tem soma de expoentes zero em ambos os geradores, logo a abelianização é (\mathbb Z^2).
- Trevo: a relação (xyx=yxy) torna-se (2x+y=x+2y), portanto (x=y), e a abelianização é (\mathbb Z).

Isso concorda com o fato geral de que a primeira homologia do complemento de um nó é (\mathbb Z), enquanto a de um enlace de duas componentes é (\mathbb Z^2).

## Verificador

`scripts/wirtinger_stage515.py` implementa redução livre de palavras, inversão e concatenação, soma de expoentes e avaliação em permutações. Verifica as relações apresentadas e a representação não abeliana do grupo do trevo em (S_3).

**Limite:** o programa verifica apresentações já fornecidas; não implementa extração automática de arcos e relações a partir de uma imagem ou de um diagrama arbitrário. A derivação topológica das apresentações permanece argumentativa e deve ser conferida com as convenções de cruzamento adotadas.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, grupos de nós e apresentações de Wirtinger.
- C. C. Adams, *The Knot Book*, grupos fundamentais e exemplos clássicos.
- J. W. Alexander, textos clássicos sobre invariantes de nós; referências primárias a conferir.

Bibliografia preliminar; edição e paginação devem ser verificadas antes de citações formais. Nenhuma alegação de originalidade ou prioridade.

## Homologação

Aguardar CI.
