# Etapa 68 — Watson, KWZ22 e comparação do tangle figure-eight — 14/12/2026

**Estado:** corrigimos a referência bibliográfica da etapa anterior, recuperamos a figura de graduação absoluta de Watson e comparamos o registro de \(T_{4_1}\) em KWZ22 com a Tabela 1 de *Thin links and Conway spheres*. A comparação revelou uma diferença de slope que exige auditoria de marcação/enquadramento.

## 1. Correção bibliográfica obrigatória

A etapa 67 sugeriu que a referência [10] de KWZ22 fosse o artigo de Watson. Isso não é correto. KWZ22 cita o trabalho de Watson como [Wat17], enquanto a bibliografia de Watson (2017) identifica sua própria referência [10] como Richard Hartley, *Knots with free period*, Canad. J. Math. 33 (1981), 91–102.

A conexão correta é:
- KWZ22, §3, remete a [Wat17, Conjecture 29] e [Wat17, Question 19];
- o artigo de Watson contém a análise das duas inversões do figure-eight na seção 7;
- a referência [10] dentro da bibliografia de Watson é Hartley, não o artigo de Watson.

A proposta de investigar a referência [10] de Watson como se fosse a ponte de normalização deve ser retirada. A fonte relevante é o próprio [Wat17], em especial a seção 7, e a comparação explícita de convenções em KWZ22.

## 2. Dado de Watson (2017): graduação absoluta das duas inversões

Na seção 7, p. 27–28, Watson apresenta a graduação absoluta de \(\kappa\) para o figure-eight. A figura mostra uma grade com:
- coordenada horizontal \(u\) (homológica), de 0 a 9;
- coordenada vertical \(2\delta\), com linhas em \(-3\) e \(-1\);
- pontos nas posições \(u=0,2,3,5\) na linha \(2\delta=-3\), e \(u=4,6,7,9\) na linha \(2\delta=-1\).

Watson afirma no Remark 31 que o figure-eight tem uma segunda inversão forte e, por ser anfiquiral e hiperbólico, o espelhamento troca as duas inversões: \((K,h_1)^*\cong(K,h_2)\). A informação absoluta distingue as inversões, embora a informação relativamente graduada não as distinga.

## 3. Dados KWZ22 para as duas inversões

KWZ22, §4, define o invariante absolutamente bigraduado \(\mathfrak{x}(K,h)\), com coordenadas homológica \(h\) e \(\delta\). A tabela usa a convenção de Sakuma para os sobrescritos 1 e 2.

Para \(4_1^1\), os autores dão:
\[
\mathfrak{x}(4_1^1)=h^{2.5}\delta^{5.5}V_{\mathfrak{x}}\oplus h^{6.5}\delta^{4.5}V_{\mathfrak{x}}.
\]
A tabela mostra para \(4_1^1\) uma grade de 2 linhas por 5 colunas, com células especiais nas posições (1,1) e (2,5), e origem absoluta indicada por \((\delta,h)=(4,2)\). Para \(4_1^2\), a mesma forma não graduada aparece com origem absoluta diferente \((\delta,h)=(-6,-7)\). O artigo alerta expressamente: comparando com [Wat17], a graduação \(\delta\) tem sinal oposto e a graduação quântica é duas vezes maior.

A Tabela 1 de KWZ22 agrupa as duas inversões de \(4_1\) com a marca \(\star\), pois seus invariantes não graduados coincidem: slope racional \(k=0\) e \(n=2\) componentes especiais \(s_2(\infty)\). A distinção só aparece no invariante absolutamente bigraduado da seção 4.

## 4. Comparação com \(T_{4_1}\) de Thin links and Conway spheres

Na Tabela 1 de *Thin links and Conway spheres* (2024), o registro de \(T_{4_1}\) é descrito por:
- componente racional \(r_1(4)\);
- componente especial \(s_4(\infty)\) nas duas graduações \(\delta_-^3\) e \(\delta_-^4\);
- \(\Theta(T_{4_1})=\{\infty\}\).

A normalização do índice especial é compatível com a descrição KWZ22 de duas componentes \(s_2(\infty)\), que, na convenção de comprimento usada em 2024, corresponde a \(s_4(\infty)\). Contudo, há uma diferença no slope racional: KWZ22 registra \(k=0\), enquanto a Tabela 1 de 2024 registra slope \(4\).

**Não concluímos** que essa diferença seja um erro, nem que identifique uma das duas inversões. Ela pode decorrer de uma diferença de enquadramento/parametrização da fronteira ou de convenção de slope entre as apresentações. Para decidir, é necessário comparar as marcações e a definição exata do slope racional em cada publicação. A diferença de 4 não pode ser removida por uma suposição.

## 5. Consequência para a identificação da entrada kht++

Os dados permitem afirmar que:
- o figure-eight tem duas inversões fortes trocadas por espelhamento;
- KWZ22 mostra que os invariantes não graduados coincidem para as duas inversões, com \(k=0\) e duas componentes especiais \(s_2(\infty)\);
- os invariantes absolutamente bigraduados distinguem \(4_1^1\) e \(4_1^2\);
- Watson também distingue as duas pela graduação absoluta;
- a Tabela 1 de 2024 usa \(r_1(4)\) e \(s_4(\infty)\).

Ainda não podemos afirmar qual das inversões corresponde à palavra Morse KWZ21a de \(T_{4_1}\). Tampouco sabemos se a diferença \(0\leftrightarrow4\) é um twist de enquadramento, uma mudança de marcação ou outra convenção. A palavra Morse e as orientações superiores não bastam para resolver isso.

## 6. Próximo passo

1. Auditar as definições de slope e a marcação da fronteira em KWZ22, KWZ19 e *Thin links and Conway spheres*.
2. Comparar os diagramas e as convenções de enquadramento, com foco na diferença de quatro unidades entre os slopes racionais.
3. Só depois converter as graduações absolutas para identificar a inversão correspondente ao arquivo kht++.
4. Manter separada a identificação da inversão da identificação dos quatro punctures na soma de \(T_b\).

## 7. Fontes

- Watson, Liam. *Khovanov homology and the symmetry group of a knot*. Advances in Mathematics 313 (2017), 915–946, seção 7, pp. 27–28. https://eprints.gla.ac.uk/139229/1/139229.pdf
- Kotelskiy, Watson e Zibrowius. *Khovanov homology and strong inversions*. Open Book Series 5 (2022), 223–244, §§1, 3–4. DOI 10.2140/obs.2022.5.223. https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf
- Kotelskiy, Watson e Zibrowius. *Thin links and Conway spheres*. Compositio Math. 160 (2024), Tabela 1 e §7.6. DOI 10.1112/S0010437X24007152. https://arxiv.org/abs/2105.06308
- Hartley, Richard. *Knots with free period*. Canad. J. Math. 33 (1981), 91–102. Esta é a referência [10] na bibliografia de Watson (2017), não a fonte da graduação do figure-eight.

## 8. Classificação

- **Fato confirmado:** Watson (2017), §7, fornece graduação absoluta para o figure-eight e afirma que o espelhamento troca as duas inversões fortes.
- **Fato confirmado:** KWZ22 distingue \(4_1^1\) e \(4_1^2\) por \(\mathfrak{x}\) absolutamente bigraduado.
- **Fato confirmado:** KWZ22 agrupa as duas inversões na Tabela 1 não graduada com \(k=0\) e \(n=2\).
- **Fato confirmado:** a Tabela 1 de 2024 registra \(T_{4_1}\) com slope racional 4 e especiais \(s_4(\infty)\).
- **Problema aberto documental:** explicar a diferença de slope 0 versus 4 entre as duas apresentações.
- **Não demonstrado:** qual inversão é a palavra Morse KWZ21a.
- **Não demonstrado:** mapa marcado dos quatro punctures para a rotação e soma de \(T_b\).

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
