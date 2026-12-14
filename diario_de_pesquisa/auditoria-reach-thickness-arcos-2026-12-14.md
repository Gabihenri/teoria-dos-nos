# Auditoria: reach, thickness e estabilidade de arcos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** auditoria bibliográfica inicial concluída; comparação conceitual registrada. Não há alegação de resultado original.

## 1. Resultado bibliográfico principal

Foi examinada a referência:

J. Cantarella, J. H. G. Fu, R. B. Kusner e J. M. Sullivan, “Ropelength criticality”, *Geometry & Topology* 18 (2014), 1973–2043, DOI 10.2140/gt.2014.18.1973.

O artigo é especialmente relevante porque não se limita a nós fechados: define curvas \(C^1\) como subvariedades compactas unidimensionais com fronteira, permitindo componentes em arco e círculos. A seção 2 trata explicitamente dos extremos por cones tangentes e cones normais.

A caracterização apresentada no artigo expressa o reach como ínfimo de raios de círculos tangentes à curva e inclui uma correção específica de extremidade. Para um arco, o cone normal no extremo é um semiespaço, e não o plano normal de um ponto interior. Portanto, a geometria das pontas é parte essencial do cálculo de reach.

O artigo também descreve thickness como restrição combinada de curvatura e autoproximidade. Em termos geométricos, a espessura é controlada por curvatura elevada (kinks) e por pares de aut contato (struts). Essa linguagem será útil para distinguir os mecanismos locais e globais que limitam o raio de um tubo.

## 2. Comparação com a separação usada nesta pesquisa

A quantidade atual
\[
\sigma(\ell_0)=\min_{|s-u|\geq\ell_0}\|a(s)-a(u)\|
\]
é uma separação de pares de pontos selecionados por distância no parâmetro.

Ela não é, por definição, o reach nem a doubly-critical self-distance. O reach é definido por unicidade do ponto mais próximo e, para arcos, incorpora o comportamento dos extremos por meio dos cones normais. A distância autocrítica considera pares críticos da função distância; não é simplesmente o mínimo sobre todos os pares com parâmetros afastados.

Conclusão: não substituir \(\sigma\) por \(2\,\mathrm{reach}\) sem um lema comparativo específico. O reach pode fornecer uma linguagem geométrica mais intrínseca para o raio tubular, mas a conversão para a cota de perturbação ainda exige demonstração.

## 3. Correção dimensional da cota anterior

A versão anterior agrupava
\[
\sup\|b-a\|+\sup\|b'-a'\|
\]
e comparava essa soma com o mínimo entre \(1/4\) e \(\sigma/4\). Isso mistura grandezas com unidades distintas: deslocamento espacial (comprimento) e erro de derivada (adimensional, para parâmetro de comprimento de arco).

A correção foi feita no Fundamentos VI: usar duas condições separadas,
\[
\sup\|b-a\|<\sigma/4,\qquad
\sup\|b'-a'\|<1/4.
\]
Opcionalmente, pode-se combiná-las numa norma normalizada que divide cada termo pela sua escala própria. A demonstração local/global permanece válida com essas duas desigualdades.

## 4. Fontes verificadas

- Cantarella, Fu, Kusner e Sullivan (2014), “Ropelength criticality”, *Geometry & Topology* 18, 1973–2043. DOI 10.2140/gt.2014.18.1973. Foram consultadas a introdução e a seção 2, em particular a definição de reach para curvas com fronteira e a caracterização por cones normais.
- Cantarella, Faber e Mullikin, “Upper bounds for ropelength as a function of crossing number”. A seção 2 apresenta thickness como o raio do maior tubo embutido e a fórmula em termos de raio mínimo de curvatura e metade da menor distância autocrítica, além de registrar a relação com reach.
- Federer (1959), “Curvature measures”, *Transactions of the American Mathematical Society* 93(3), 418–491. DOI 10.1090/S0002-9947-1959-0110078-1. Fonte fundadora para conjuntos de alcance positivo.

## 5. Consequência para o programa de pesquisa

A literatura já fornece uma teoria de reach/thickness que contempla arcos com extremos, portanto não podemos apresentar a simples aplicação desses conceitos a fios abertos como novidade.

O espaço de investigação mais específico permanece:
- estabilidade quantitativa sob uma classe declarada de perturbações que fixa colares;
- relação exata entre o raio de estabilidade da interpolação e o reach/thickness do arco;
- comportamento da estimativa quando se relaxam as condições de extremidade;
- extensão a tangles e a tubos com espessura positiva.

Essas questões precisam de revisão bibliográfica adicional antes de qualquer alegação de originalidade.

## 6. Próximo passo técnico

Tentar provar uma desigualdade explícita entre \(\sigma(\ell_0)\) e o reach, ou identificar um contraexemplo que mostre por que tal desigualdade não vale na forma desejada. Em paralelo, formular a versão para arcos com condições de extremidade do artigo de Cantarella et al., sem impor indevidamente que todos os pontos da fronteira sejam fixos.
