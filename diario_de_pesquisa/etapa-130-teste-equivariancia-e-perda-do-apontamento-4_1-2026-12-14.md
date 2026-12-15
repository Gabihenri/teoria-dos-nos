# Etapa 130 — Equivariância, perda do apontamento e simetria de T₄₁ — 14/12/2026

## 1. Pergunta e escopo

Testar se os invariantes publicados para o tangle do figure-eight distinguem o extremo especial \(*\), e se a eventual coincidência algébrica pode ser interpretada como uma simetria geométrica do tangle que permuta extremos.

A investigação retoma, sem repetir, as Etapas 78, 85, 86, 119–129. Em particular, a Etapa 86 já corrigiu a distinção entre a equivariância geral em \(\operatorname{Mod}(S^2_4)\) e a ação em coordenadas de slope de \(\operatorname{Mod}(S^2_{4,*})\).

## 2. Três níveis que não podem ser confundidos

Há três perguntas diferentes:

1. **Independência algébrica:** o complexo de cadeia antes da passagem às curvas depende do extremo escolhido?
2. **Equivariância geométrica:** como as curvas mudam quando se reparametriza a esfera de quatro punctures?
3. **Simetria do tangle:** existe um homeomorfismo da bola que preserva o par \((B^3,T_{4_1})\) e induz uma permutação não trivial dos quatro extremos?

Uma resposta afirmativa à primeira ou à segunda não implica a terceira. Um isomorfismo de invariantes não é, por si só, um homeomorfismo do tangle.

## 3. O que KWZ24 efetivamente prova

Na §5.1, KWZ24, Teorema 5.2, afirma para todo \(\tau\in\operatorname{Mod}(S^2_4)\):
\[
\widetilde{\operatorname{Kh}}(\tau(T))
=\tau\bigl(\widetilde{\operatorname{Kh}}(T)\bigr),
\qquad
\widetilde{\operatorname{BN}}(\tau(T))
=\tau\bigl(\widetilde{\operatorname{BN}}(T)\bigr).
\]
Isso é **equivariância**, não invariância: o lado direito é a imagem da multicurva pela classe de mapeamento. A igualdade com a multicurva original só decorre se houver uma simetria adicional dessa multicurva.

A Remark 5.3 esclarece que, sobre o campo \(\mathbb F\) usado no artigo, o extremo distinguido \(*\) só entra na segunda etapa da construção dos invariantes de curvas. Fora da característica 2, ele também afeta sinais na primeira etapa.

Consequência rigorosa e limitada: sobre \(\mathbb F_2\), o complexo algébrico da primeira etapa, isoladamente, não contém informação suficiente para reconstruir qual extremo foi escolhido como \(*\). A passagem desse complexo para curvas em \(S^2_{4,*}\) exige o dado adicional do extremo e da parametrização. Isso é uma perda de informação no nível do complexo abstrato; não prova que todas as multicurvas apontadas resultantes sejam iguais.

Fontes primárias:
- KWZ24, §5.1, Teorema 5.2 e Remark 5.3: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- KWZ19, Teorema 1.13, citado por KWZ24 para a naturalidade da identificação parametrizada.

## 4. O grupo apontado e a mudança do extremo

Na §5.3, KWZ24 define as curvas \(r_n(p/q)\) e \(s_{2n}(p/q)\) pela ação de
\[
\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z),
\]
explicitamente o grupo que fixa o puncture especial \(*\).

Portanto:
- uma classe de \(\operatorname{Mod}(S^2_{4,*})\) preserva o extremo especial;
- uma permutação que move \(*\) pertence, em geral, ao grupo não apontado \(\operatorname{Mod}(S^2_4)\), mas não ao estabilizador apontado dessa carta;
- para comparar slopes depois de mover \(*\), é preciso transportar a marcação e depois especificar uma nova identificação com o modelo apontado.

Este é precisamente o cuidado registrado na Etapa 86. Não se deve concluir que uma mudança de extremo invalida a equivariância geral do Teorema 5.2; ela apenas impede reutilizar sem transporte as mesmas coordenadas de slope.

## 5. O que os dados específicos de T₄₁ mostram

KWZ24, §7.6, registra:
- as duas strong inversions do figure-eight produzem tangles mirror um do outro;
- \(\widetilde{\operatorname{Kh}}(T_{4_1})\) tem duas componentes especiais de slope \(\infty\), em graduações \(\delta\) adjacentes;
- \(\operatorname{HFT}(T_{4_1})\) contém duas conjugate pairs de curvas especiais correspondentes;
- as componentes racionais dos dois invariantes têm o mesmo slope.

A nota da Tabela 1 explica que a entrada \(s_4(\infty)\) em HFT representa as curvas conjugadas \(s_1(\infty;1,2)\) e \(s_1(\infty;3,4)\), em graduações \(\delta\) idênticas. Isso registra uma divisão em dois pares na parametrização não apontada de HFT; não escolhe um único puncture como especial na esfera \(S^2_{4,*}\).

Do lado de Khovanov, a notação tabulada \(s_4(\infty)\) e as graduações absolutas descrevem os tipos, slopes e gradings das componentes, mas a figura/tabela não rotula qual extremo concreto de \(T_{4_1}\) é \(*\). A Etapa 128 já verificou essa ausência no diagrama e a Etapa 129 verificou que a entrada do atlas kht++ tampouco registra o apontamento.

Fontes:
- KWZ24, §7.6 e Tabela 1: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- KWZ21b, §2 e Tabela 1: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf

## 6. O teste de simetria geométrica continua em aberto

Para provar que uma permutação de extremos é realizada por uma simetria do tangle, seria necessário construir ou classificar um homeomorfismo
\[
F:(B^3,T_{4_1})\longrightarrow(B^3,T_{4_1})
\]
e calcular a permutação induzida por \(F|_{\partial B^3}\) nos quatro extremos. Alternativamente, uma classificação do grupo de simetrias do par poderia excluir ou restringir essas permutações.

As fontes examinadas nesta etapa não fornecem tal homeomorfismo nem uma classificação do grupo de simetrias do tangle \(T_{4_1}\). O Teorema 5.2 de KWZ24 trata da naturalidade do invariante sob reparametrizações da esfera, não da extensão dessas reparametrizações a automorfismos do par tridimensional \((B^3,T_{4_1})\).

Logo, não concluímos que exista — nem que não exista — uma simetria geométrica que mova \(*\). Também não deduzimos a simetria geométrica a partir da coincidência de slopes, gradings ou tipos de curvas.

## 7. Resultado e classificação

- **Fato publicado:** KWZ24, Teorema 5.2, estabelece equivariância dos invariantes de curvas sob \(\operatorname{Mod}(S^2_4)\), não invariância automática.
- **Fato publicado:** sobre \(\mathbb F_2\), o extremo distinguido só entra na segunda etapa da construção de \(\widetilde{\operatorname{Kh}}\) e \(\widetilde{\operatorname{BN}}\) (Remark 5.3).
- **Consequência demonstrada:** o complexo abstrato da primeira etapa, sobre \(\mathbb F_2\), não pode recuperar sozinho a escolha de \(*\); a construção geométrica exige essa marcação adicional.
- **Fato publicado:** as coordenadas de slope de §5.3 usam \(\operatorname{Mod}(S^2_{4,*})\), que fixa o puncture especial.
- **Fato publicado:** para \(T_{4_1}\), KWZ24 relata duas componentes especiais de Khovanov em slope \(\infty\), em gradings adjacentes, e duas conjugate pairs especiais em HFT.
- **Limite documental:** os dados publicados consultados não identificam um extremo específico do diagrama de \(T_{4_1}\) como \(*\).
- **Não demonstrado:** existência ou inexistência de automorfismo do par \((B^3,T_{4_1})\) que mova o extremo especial.
- **Não permitido inferir:** coincidência de invariantes implica equivalência de tangles apontados ou simetria geométrica.
- **Sem alegação de originalidade ou prioridade.**

## 8. Próximo passo

A próxima etapa deve tratar o problema geométrico diretamente: recuperar uma descrição diagramática completa de \(T_{4_1}\), calcular seu grupo de simetrias como tangle (com a ação na fronteira), e comparar a imagem desse grupo com as permutações possíveis dos quatro extremos. Se não houver descrição publicada suficiente, construir uma apresentação explícita e provar quais permutações se estendem, sem usar os invariantes como substituto da prova topológica.

## 9. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), 1467–1524, §5.1, Teorema 5.2, Remark 5.3, §5.3, §7.6 e Tabela 1. DOI: 10.1112/S0010437X24007152. https://doi.org/10.1112/S0010437X24007152
- A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, §2 e Tabela 1. DOI: 10.2140/obs.2022.5.223. https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf
- Diário de pesquisa, Etapas 78, 85, 86, 119–129.
