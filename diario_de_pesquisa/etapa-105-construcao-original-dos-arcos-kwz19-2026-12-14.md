# Etapa 105 — Construção original dos arcos em KWZ19 — 14/12/2026

## 1. Fonte primária recuperada

Foi localizado o texto original:
A. Kotelskiy, L. Watson e C. Zibrowius, “Immersed curves in Khovanov homology”, arXiv:1910.14584v2 (17/12/2019).

PDF: https://arxiv.org/pdf/1910.14584

A fonte permite avançar além da leitura isolada da Figura 13 de KWZ24. A definição da superfície parametrizada está na §1.2, pp. 2–3, especialmente Figura 1; a relação entre os arcos e os geradores aparece no Exemplo 1.6 e no texto imediatamente posterior; a naturalidade está no Teorema 1.13, p. 7.

## 2. Definição original da superfície

Na p. 2, os autores definem \(S^2_{4,*}\) como a esfera quatro-puncturada com:
1. um puncture especial \(*\);
2. dois arcos cinzentos parametrizadores que separam os outros três punctures;
3. uma imersão/embedding do quiver da álgebra \(B\) na superfície.

Os autores também identificam os chords de fronteira no puncture especial pelos símbolos \(S\) e \(D\), conforme a retração por deformação de \(S^2_{4,*}\) ao quiver.

Isso corrige uma lacuna da investigação anterior: os dois arcos não são apenas traços ilustrativos na Figura 13 de KWZ24. Eles fazem parte dos dados da superfície parametrizada usada na classificação geométrica dos complexos.

## 3. Função dos arcos na classificação

O Exemplo 1.6, p. 3, e o texto subsequente afirmam que:
- os geradores de um complexo correspondem aos pontos de interseção da curva imersa com os dois arcos parametrizadores;
- cada segmento da curva, após a retração da superfície ao quiver, determina um caminho no quiver;
- esse caminho determina a potência de \(S\) ou \(D\) que aparece na componente correspondente do diferencial.

Portanto, os arcos codificam a parametrização algébrica da superfície e não devem ser confundidos com os componentes do invariante \(\widetilde{Kh}(T)\) ou \(\widetilde{BN}(T)\).

A Figura 1 mostra simultaneamente os dois arcos cinzentos, o puncture especial, os outros punctures e o quiver embutido. A Figura 2 ilustra como curvas e interseções com os arcos recuperam geradores e diferenciais.

## 4. O alcance exato do Teorema 1.13

O Teorema 1.13 afirma, sobre \(\mathbb F_2\), que para um tangle apontado \(T\) e uma classe \(\rho\) do grupo de mapeamentos da esfera quatro-puncturada que fixa o puncture especial:
\[
\widetilde{BN}(\rho(T);\mathbb F_2)
=\rho(\widetilde{BN}(T;\mathbb F_2)),
\]
\[
\widetilde{Kh}(\rho(T);\mathbb F_2)
=\rho(\widetilde{Kh}(T;\mathbb F_2)),
\qquad
Kh(\rho(T);\mathbb F_2)
=\rho(Kh(T;\mathbb F_2)).
\]

Esse teorema estabelece naturalidade dos invariantes sob a ação do grupo de mapeamentos que fixa o puncture especial. Ele não fornece, por si só, a matriz da rotação geométrica específica usada na soma de \(T_{4_1}\) que produz \(T_b\). Para obter essa matriz, ainda é preciso identificar a rotação espacial com uma classe \(\rho\) na superfície parametrizada.

## 5. Correção de escopo em relação à Etapa 104

A Etapa 104 concluiu corretamente que a Figura 13 de KWZ24 não lista coordenadas ou palavras combinatórias dos caminhos. Porém, a formulação de que faltava recuperar a própria definição dos arcos precisa ser refinada: essa definição abstrata já está presente em KWZ19, §1.2 e Figura 1.

O que a fonte original fornece:
- o papel topológico dos dois arcos;
- a posição relativa do puncture especial;
- a relação dos arcos com o quiver;
- a função dos pontos de interseção como geradores.

O que ainda não fornece em formato combinatório pronto para nosso cálculo:
- coordenadas integrais de todos os vértices/extremos no recobrimento;
- palavras de caminho dos arcos no grupoide fundamental relativo;
- identificação marcada desses arcos com os endpoints do input do kht++;
- a classe \(\rho\) que representa a rotação de 90 graus mencionada em KWZ24 §7.8.

Assim, a investigação agora tem uma base mais precisa: não precisamos redescobrir o papel dos arcos, mas traduzir a Figura 1 e a retração ao quiver em um modelo combinatório compatível com a base de slopes.

## 6. Consequência para o teste do twist

O critério da Etapa 102 continua válido:
\[
[A(\alpha_i)]-[S(\alpha_i)]
=2\varepsilon(\,S(\alpha_i)\cdot c_\infty\,)[c_\infty].
\]
A Etapa 103 identificou \(c_\infty\) no chart modular condicional. A Etapa 105 identifica o papel dos arcos na superfície abstrata, mas não determina ainda os números de interseção com \(c_\infty\), pois a identificação entre a base de slopes e o quiver/arcos precisa ser explicitada.

O caminho correto agora é:
1. reconstruir um modelo de \(S^2_{4,*}\) com punctures, arcos e quiver conforme a Figura 1 de KWZ19;
2. determinar uma curva essencial representante de slope \(\infty\) nesse mesmo modelo;
3. calcular as interseções algébricas dos arcos ou de suas imagens pela rotação com essa curva;
4. só depois transportar a conclusão para o tangle \(T_{4_1}\) e para a colagem de §7.8.

## 7. Classificação

- **Confirmado pela fonte primária:** os dois arcos são dados da superfície parametrizada \(S^2_{4,*}\), junto com o puncture especial e o quiver embutido.
- **Confirmado pela fonte primária:** interseções de curvas com os dois arcos correspondem a geradores dos complexos; segmentos entre interseções codificam potências de \(S\) ou \(D\).
- **Confirmado pela fonte primária:** o Teorema 1.13 estabelece naturalidade dos invariantes sob classes de mapeamento que fixam o puncture especial, sobre \(\mathbb F_2\).
- **Não determinado:** coordenadas/palavras relativas explícitas dos arcos no recobrimento.
- **Não determinado:** identificação do input kht++ com a marcação da Figura 1.
- **Não determinado:** a classe modular da rotação de §7.8.
- **Sem alegação de novidade.**

## 8. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Immersed curves in Khovanov homology”, arXiv:1910.14584v2, §§1.2 e 1.4, Figura 1, Figura 2, Exemplo 1.6 e Teorema 1.13. https://arxiv.org/abs/1910.14584
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), Exemplo 5.4, Figura 13, §6.1 e §7.8, DOI 10.1112/S0010437X24007152.
- Etapas 102, 103 e 104 deste diário.
