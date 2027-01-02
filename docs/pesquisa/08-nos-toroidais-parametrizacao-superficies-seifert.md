# Nós toroidais: parametrização, tranças e superfícies de Seifert

## 1. Definição e convenções

Sejam p,q inteiros positivos, coprimos e maiores que 1. O nó toroidal T(p,q) é a curva simples fechada sobre um toro não trivialmente enrolada p vezes na direção longitudinal e q vezes na direção meridional, conforme a convenção de parametrização abaixo. Como gcd(p,q)=1, a curva tem uma única componente. **A parametrização abaixo é usada somente no caso coprimo.** Se d=gcd(p,q)>1, o fecho da trança padrão tem d componentes, mas a fórmula paramétrica de uma única curva, sem deslocamentos adicionais, não representa esse enlace: ela deixa de ser injetiva e sua imagem não é a união dos d componentes.

Fixamos um toro de revolução com raio maior R e raio menor r, com R>r>0. Uma parametrização é
\[
\boxed{
\begin{aligned}
x(t)&=(R+r\cos(qt))\cos(pt),\\
y(t)&=(R+r\cos(qt))\sin(pt),\\
z(t)&=r\sin(qt),
\end{aligned}
\quad 0\le t<2\pi.}
\]
A curva está contida no toro
\[
(\sqrt{x^2+y^2}-R)^2+z^2=r^2.
\]
A condição gcd(p,q)=1 garante que o menor período positivo que simultaneamente fecha as duas fases é 2π.

## 2. Por que a parametrização define um nó

A aplicação t ↦ (pt mod 2π, qt mod 2π) percorre a curva de inclinação (p,q) no toro de parâmetros. Se dois parâmetros t₁,t₂ produzem o mesmo ponto do toro, então
\[
p(t_1-t_2)\in2\pi\mathbb Z,
\qquad q(t_1-t_2)\in2\pi\mathbb Z.
\]
Como gcd(p,q)=1, existem inteiros a,b com ap+bq=1. Tomando a combinação linear das duas relações, obtemos
\[
t_1-t_2\in2\pi\mathbb Z.
\]
Logo a parametrização é injetiva em [0,2π), e sua imagem é uma única curva fechada simples no toro. A derivada não se anula: as duas velocidades angulares p e q não são simultaneamente nulas. Portanto, a imagem é um embedding suave de S¹ em R³.

## 3. Descrição por tranças

Com a convenção de trança positiva, T(p,q) é o fecho da trança
\[
\boxed{\beta_{p,q}=(\sigma_1\sigma_2\cdots\sigma_{p-1})^q\in B_p.}
\]
O fecho tem uma componente quando gcd(p,q)=1. Essa descrição liga a parametrização espacial à representação combinatória por diagramas e permite aplicar o algoritmo de Seifert.

A identificação da parametrização com o fecho da trança depende da convenção de qual direção do toro é chamada p e qual é chamada q. A troca p↔q preserva o tipo não orientado do nó T(p,q), mas altera o número de fios na apresentação escolhida.

## 4. Superfície de Seifert e cálculo do gênero

Aplicamos o algoritmo de Seifert ao diagrama padrão do fecho da trança positiva acima. A suavização orientada dos cruzamentos produz p círculos de Seifert. Cada uma das q(p−1) ocorrências de geradores na palavra da trança corresponde a uma banda orientada. A superfície construída tem, portanto,
\[
\chi=p-q(p-1).
\]
Como gcd(p,q)=1, o fecho tem uma componente de bordo. Para uma superfície orientável conexa com uma componente de bordo,
\[
\chi=2-2g-1=1-2g.
\]
Consequentemente,
\[
\boxed{g=\frac{(p-1)(q-1)}2.}
\]

Este argumento constrói uma superfície de Seifert de gênero indicado. Para concluir que esse é o gênero mínimo, usa-se o teorema clássico de que o gênero de T(p,q) é (p−1)(q−1)/2 (por exemplo, Lickorish, *An Introduction to Knot Theory*, GTM 175, Theorem 8.6). A construção por Seifert fornece a cota superior; a cota inferior pode ser obtida pela largura do polinômio de Alexander e a desigualdade de gênero correspondente. O cálculo de Euler acima, sozinho, fornece uma superfície explícita e uma cota superior, não prova minimalidade.

## 5. Exemplos e tabela de valores

| Nó toroidal | Fios p | Expoente q | Círculos de Seifert | Bandas | Gênero da superfície construída |
|---|---:|---:|---:|---:|---:|
| T(2,3) | 2 | 3 | 2 | 3 | 1 |
| T(2,5) | 2 | 5 | 2 | 5 | 2 |
| T(3,4) | 3 | 4 | 3 | 8 | 3 |
| T(3,5) | 3 | 5 | 3 | 10 | 4 |
| T(4,5) | 4 | 5 | 4 | 15 | 6 |

Os valores são obtidos por χ=p−q(p−1) e g=(1−χ)/2. A tabela não é uma busca computacional de gêneros mínimos.

## 6. Visualização 3D e gráfico de gênero

O script `simulacoes/nos_toroidais_3d.py` implementa a parametrização para p e q fornecidos pelo usuário. Também calcula o número de círculos e bandas do algoritmo de Seifert e o gênero da superfície construída. A figura mostra a curva sobre o toro de suporte; **não desenha a superfície de Seifert** e não certifica a minimalidade do gênero.

Execução:

```bash
python -m pip install numpy matplotlib
python simulacoes/nos_toroidais_3d.py --p 3 --q 5 --output T35.png
```

A condição de entrada gcd(p,q)=1 é verificada pelo programa. Para explorar uma sequência de exemplos, o gráfico do gênero teórico pode ser produzido com:

```bash
python simulacoes/nos_toroidais_3d.py --plot-genus --max-p 8 --max-q 12
```

O gráfico usa a fórmula clássica do gênero mínimo como referência matemática; a figura 3D é uma visualização da curva parametrizada.

## 7. Diagrama da construção por tranças e bandas

```mermaid
flowchart TD
    A["Trança positiva (σ₁…σₚ₋₁)ᑫ"] --> B["Fecho da trança"]
    B --> C["Diagrama orientado de T(p,q)"]
    C --> D["Suavização de Seifert"]
    D --> E["p círculos de Seifert"]
    E --> F["Anexar q(p−1) bandas"]
    F --> G["χ = p − q(p−1)"]
    G --> H["Uma componente de bordo: g = (1−χ)/2"]
```

## 8. Limites e classificação epistemológica

- **Demonstrado neste capítulo:** a parametrização é um embedding quando gcd(p,q)=1; o cálculo combinatório de Euler da superfície produzida pelo algoritmo de Seifert.
- **Resultado clássico citado:** a minimalidade e a fórmula do gênero de T(p,q).
- **Verificação computacional:** o script testa a coprimalidade, calcula valores inteiros e gera visualizações; não prova a minimalidade.
- **Não realizado:** uma visualização 3D da superfície de Seifert efetiva, uma prova independente de minimalidade ou uma classificação de isotopia a partir da imagem.
- **Convenção:** p é o número de fios e q é a potência do ciclo padrão de geradores. Outras convenções podem trocar os parâmetros.

## Referências

- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- C. C. Adams, *The Knot Book*, American Mathematical Society, 2004.
- J. S. Birman, *Braids, Links, and Mapping Class Groups*, Princeton University Press, 1974.

A fórmula de gênero mínimo é citada em Lickorish, *An Introduction to Knot Theory*, Graduate Texts in Mathematics 175, Springer (1997), Theorem 8.6. A edição e a paginação das demais referências devem ser conferidas antes de submissão bibliográfica formal.
