# Auditoria do Capítulo 8 — nós toroidais, tranças e superfícies de Seifert

**Data:** 02/01/2027  
**Fonte primária auditada:** `docs/pesquisa/08-nos-toroidais-parametrizacao-superficies-seifert.md`  
**Blob SHA da fonte auditada:** `d828e3f3fc35775ee70c030320ccb322f0d4ca48`  
**Escopo:** definições, parametrização, embedding, trança, algoritmo de Seifert, Euler/gênero, exemplos, script e referências.  
**Classificação:** **CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL**. Núcleo coprimo consistente; foi detectada e corrigida uma afirmação errada sobre o caso não coprimo, além de ajustes de convenção e bibliografia.

## 1. Definições e convenções

A fonte toma (p,q>1), coprimos, e usa
[
x(t)=(R+rcos qt)cos pt,quad
y(t)=(R+rcos qt)sin pt,quad z(t)=rsin qt.
]
Com (R>r>0), o raio cilíndrico (R+rcos(qt)) é estritamente positivo. Assim, as coordenadas angulares no toro são bem definidas: (pt) é a fase longitudinal e (qt) a fase meridional. A frase da fonte que atribui (p) voltas à direção longitudinal e (q) à meridional está de acordo com a parametrização, desde que se mantenha essa convenção explicitamente.

A equação do toro de suporte está correta:
[
(sqrt{x^2+y^2}-R)^2+z^2=r^2.
]
A hipótese (R>r) evita o eixo e permite recuperar as duas fases angulares.

**Ajuste aplicado:** a versão LaTeX explicita que a orientação do toro e do espaço ambiente fixa a convenção de trança positiva; não afirma destreza sem essa escolha.

## 2. Prova de embedding

Se dois parâmetros dão o mesmo ponto, a positividade (R+rcos(qt)>0) permite concluir
[
p(t_1-t_2)=2pi m,qquad q(t_1-t_2)=2pi n.
]
Como (gcd(p,q)=1), existem (a,binmathbb Z) com (ap+bq=1); logo
[
t_1-t_2=2pi(am+bn)in2pimathbb Z.
]
Portanto a aplicação é injetiva em ([0,2pi)) e fecha em (2pi). A regularidade também está correta: no toro de parâmetros, o vetor velocidade angular ((p,q)) nunca é nulo. Como o domínio é compacto, a imersão injetiva (S^1	omathbb R^3) é um embedding.

A afirmação de que (gcd(p,q)=d>1) produz (d) componentes está correta para a curva parametrizada, embora a parametrização de uma volta percorra cada componente mais de uma vez quando não se reduz o período. Recomenda-se explicitar a decomposição em (d) componentes e distinguir a parametrização total do percurso de uma componente.

## 3. Descrição por tranças

A palavra
[
(sigma_1cdotssigma_{p-1})^qin B_p
]
é a apresentação padrão do fecho positivo do nó toroidal com (p) fios e potência (q), sob a convenção fixada. O número de componentes do fecho é (gcd(p,q)).

**Ressalva:** a fonte já reconhece que trocar (p,q) altera o número de fios, ainda que (T(p,q)) e (T(q,p)) representem o mesmo tipo não orientado. Preservar essa distinção em todo o livro; não trocar parâmetros dentro da palavra de trança sem declarar a nova apresentação.

## 4. Algoritmo de Seifert e Euler

Para o fecho da trança positiva, o algoritmo produz (p) círculos de Seifert e uma banda por cruzamento. A palavra tem (q(p-1)) letras, logo há (q(p-1)) bandas. Assim
[
chi=p-q(p-1).
]
Para (gcd(p,q)=1), o fecho tem uma componente. A superfície orientável conexa com uma borda satisfaz (chi=1-2g), e a superfície construída tem
[
g_S=rac{(p-1)(q-1)}2.
]
O cálculo é correto.

A fonte distingue corretamente o gênero da superfície construída da prova de que é o gênero mínimo. A afirmação clássica (g(T(p,q))=(p-1)(q-1)/2) deve receber referência precisa e citação no corpo. Lickorish, *An Introduction to Knot Theory*, GTM 175, Springer (1997), Theorem 8.6, é referência indicada para a fórmula; a prova por Seifert algorithm fornece a cota superior e a largura do polinômio de Alexander fornece a cota inferior. A fonte deve deixar claro que o cálculo de Euler isolado não demonstra minimalidade.

## 5. Exemplos e verificação aritmética

A tabela foi recalculada diretamente:
- (T(2,3)): (2) círculos, (3) bandas, (chi=-1), (g_S=1).
- (T(2,5)): (2), (5), (chi=-3), (g_S=2).
- (T(3,4)): (3), (8), (chi=-5), (g_S=3).
- (T(3,5)): (3), (10), (chi=-7), (g_S=4).
- (T(4,5)): (4), (15), (chi=-11), (g_S=6).

Todos os valores estão corretos. O rótulo da última coluna deve continuar “gênero da superfície construída” até a minimalidade ser invocada separadamente.

## 6. Script e visualização

O script real `simulacoes/nos_toroidais_3d.py` foi lido. Ele implementa as mesmas equações, verifica (p,q\ge2) e coprimalidade, imprime círculos/bandas/(chi)/(g_S), desenha a curva sobre o toro e a projeção (xy). A docstring declara corretamente que não constrói a superfície de Seifert nem certifica minimalidade.

A opção `--plot-genus` calcula a fórmula clássica como referência e percorre (p\le q), coprimos. O código é coerente com o texto. Pequena ressalva: a malha do toro é ilustrativa e o gráfico de gênero não é um teste de topologia ou de minimalidade.

## 7. Referências e lacunas bibliográficas

A lista original cita Rolfsen, Adams e Birman, mas sem edição/páginas/teoremas, e não liga a fórmula de gênero a uma referência específica no corpo. Para a versão LaTeX de trabalho, será adicionada a referência de Lickorish (GTM 175, 1997, Theorem 8.6) como fonte explícita para o gênero mínimo. Birman sustenta a linguagem de tranças; Rolfsen e Adams são referências de contexto. As edições e paginações exatas das referências originais devem ser conferidas antes de submissão editorial.

## 8. Estado epistemológico

- **Demonstrado no capítulo:** embedding da parametrização para (gcd(p,q)=1); contagem de círculos e bandas na aplicação do algoritmo de Seifert; cálculo exato de (chi) e do gênero da superfície construída.
- **Teorema clássico importado:** minimalidade do gênero e fórmula (g(T(p,q))=(p-1)(q-1)/2), com citação explícita a Lickorish.
- **Computacional:** implementação da parametrização e aritmética dos exemplos; a imagem não prova isotopia, superfície de Seifert ou minimalidade.
- **Fora do escopo:** construção visual da superfície de Seifert efetiva e classificação de isotopia a partir das imagens.

## 9. Decisão editorial e próximos passos

1. A fonte matemática pode ser convertida para LaTeX como capítulo de trabalho, com as ressalvas acima.
2. Não declarar o capítulo aprovado nem o gênero mínimo como resultado provado apenas pela contagem de Euler.
3. Após a conversão, compilar no workflow existente, conferir referências, e fazer auditoria visual específica das tabelas/equações/diagramas.
4. Não alterar ou homologar etapas AH por causa desta auditoria editorial.

**Resultado:** auditoria registrada como **CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL**; conversão LaTeX preparada como versão de trabalho.
\n\n## 10. Execução editorial nesta rodada\n\n- Corrigida a afirmação não coprima sobre a parametrização; a fonte real e o arquivo LaTeX agora separam o nó parametrizado (caso coprimo) do fecho da trança com d componentes.\n- Criado `latex/volume-I/chapters/ch08-torus-knots-seifert-surfaces.tex`.\n- Adicionadas entradas BibTeX para Lickorish, Birman, Rolfsen e Adams; Lickorish Theorem 8.6 é citado para a minimalidade do gênero.\n- Capítulo 8 incluído em `latex/volume-I/main.tex` como capítulo de trabalho.\n- A inclusão não representa homologação: compilação, referências, inspeção visual e revisão matemática/editorial permanecem pendentes.\n