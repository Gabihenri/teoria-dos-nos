# Etapa 559 — equivalência de extensões, órbitas de automorfismos e isomorfismo dos grupos totais — 15/12/2026

## Objetivo

Auditar a passagem das Etapas 548–551 entre quatro relações que não devem ser confundidas:

1. equivalência estrita de extensões, com núcleo e quociente identificados;
2. equivalência após automorfismo do núcleo;
3. equivalência após automorfismo do quociente;
4. isomorfismo abstrato dos grupos totais.

A questão decisiva é se, nesta família específica, a quarta relação coincide com a órbita conjunta das ações das duas anteriores. A resposta é afirmativa nos regimes já estudados, mas por razões diferentes nos casos esférico e não esférico.

## 1. A classificação estrita por \(H^2\)

Considere uma extensão central
\[
1\longrightarrow A\xrightarrow{\iota}E\xrightarrow{\pi}Q\longrightarrow1,
\qquad A\le Z(E).
\]
Com a ação trivial de \(Q\) em \(A\), as classes de equivalência de extensões que preservam as identificações de \(A\) e \(Q\) são classificadas por
\[
H^2(Q;A).
\]

“Equivalência estrita” significa que o isomorfismo entre os grupos médios faz comutar o diagrama e induz a identidade tanto em \(A\) quanto em \(Q\). Logo, para identificações fixadas,
\[
\boxed{E_\xi\sim_{\mathrm{estrita}}E_{\xi'}
\iff \xi=\xi'.}
\]

Essa relação é mais rígida que o isomorfismo abstrato dos grupos médios: o último não exige que um isomorfismo preserve as identificações escolhidas do núcleo e do quociente.

A classificação por \(H^2\) é o Teorema 3.12 de Brown, *Cohomology of Groups*, cap. IV, §3. A ação natural de automorfismos segue da functorialidade em coeficientes e no grupo.

## 2. Equivalência após automorfismos do núcleo e do quociente

Se \(\alpha\in\operatorname{Aut}(A)\) e \(\phi\in\operatorname{Aut}(Q)\), a classe da extensão transforma-se pela ação natural
\[
\xi\longmapsto \alpha_*\bigl((\phi^{-1})^*\xi\bigr),
\]
ou pela fórmula equivalente com \(\phi^*\), conforme a orientação adotada para o diagrama de equivalência. A escolha entre \(\phi\) e \(\phi^{-1}\) não altera a órbita.

Assim, a equivalência de extensões permitindo automorfismos nas extremidades é precisamente a equivalência por órbitas de
\[
\operatorname{Aut}(A)\times\operatorname{Aut}(Q)
\]
sobre \(H^2(Q;A)\). Não é correto identificar essa órbita com uma classe individual de \(H^2\).

A classificação abstrata dos grupos médios pode, em geral, ser ainda mais grosseira: se o núcleo não for característico, um isomorfismo dos grupos médios pode nem sequer preservar o subgrupo que foi escolhido como núcleo. Por isso, a caracteristicidade do núcleo precisa ser demonstrada antes de converter a classificação de extensões em classificação de grupos totais.

## 3. Quando o isomorfismo total força a órbita de extensões

Se \(F:E\to E'\) é um isomorfismo dos grupos médios e \(A=Z(E)\), \(A'=Z(E')\), então
\[
F(Z(E))=Z(E').
\]
Logo \(F\) induz automaticamente:
- um automorfismo \(\alpha:A\to A'\);
- um isomorfismo \(\phi:Q\to Q'\) dos quocientes.

A naturalidade da classificação por \(H^2\) implica que as classes correspondem sob a ação conjunta \((\alpha,\phi)\). Reciprocamente, se as classes correspondem sob automorfismos das extremidades, a classificação de extensões fornece um isomorfismo dos grupos médios que realiza esses mapas.

Portanto, **quando o núcleo identificado é característico e coincide com o centro**, temos nesta situação:
\[
\boxed{
E\cong E'
\iff
[\xi]\text{ e }[\xi']\text{ pertencem à mesma órbita de }
\operatorname{Aut}(A)\times\operatorname{Aut}(Q).
}
\]
O enunciado requer a mesma classe de quocientes, ou um isomorfismo de quocientes previamente escolhido. Se os quocientes variam, é necessário incluir todos os isomorfismos \(Q\to Q'\).

Nos casos esféricos \(2\le\Delta\le5\), o núcleo da extensão binária é \(N=\langle h^2\rangle\), não o centro inteiro. Contudo, \(Z(E)=\langle h\rangle\cong C_{2n}\) e \(N\) é seu único subgrupo de ordem \(n=|p|\). Assim \(N\) também é característico. A versão do argumento continua válida, embora não se deva dizer que \(N=Z(E)\).

## 4. Auditoria do regime esférico \(2\le\Delta\le5\)

Aqui
\[
A=C_n,\qquad Q=B_\Delta,\qquad
H^2(B_\Delta;C_n)\cong C_m,
\]
com
\[
m=
\begin{cases}
4&\Delta=2,\\
3&\Delta=3,\\
2&\Delta=4,\\
1&\Delta=5.
\end{cases}
\]
A classe de cirurgia é geradora. A ação de um automorfismo do núcleo \(C_n\) é multiplicação por uma unidade \(u\in(\mathbb Z/n)^\times\), reduzida módulo \(m\).

Como \(m\mid n\) e \(m\in\{2,3,4\}\), a redução
\[
(\mathbb Z/n)^\times\longrightarrow(\mathbb Z/m)^\times
\]
é sobrejetiva. Portanto, a ação de automorfismos do núcleo já é transitiva sobre os geradores de \(C_m\). Não precisamos classificar toda a ação de \(\operatorname{Aut}(B_\Delta)\) para concluir que as extensões cirúrgicas com o mesmo \((\Delta,n)\) estão numa única órbita conjunta.

Consequências:
- \(\Delta=2\): as classes estritas \(1\) e \(3\) em \(C_4\) são relacionadas por inversão do núcleo;
- \(\Delta=3\): \(1\) e \(2\) em \(C_3\) são relacionadas;
- \(\Delta=4\): há um único gerador em \(C_2\);
- \(\Delta=5\): \(H^2=0\).

A afirmação de isomorfismo dos grupos totais nas Etapas 532–533 decorre da característica de \(N\) e da transitividade acima; não decorre da igualdade estrita das classes.

## 5. Auditoria do regime hiperbólico \(\Delta\ge7\)

O quociente é
\[
\Gamma_\Delta=\pi_1^{\rm orb}(S^2(2,3,\Delta)).
\]
O orbifold é compacto, orientável, hiperbólico, sem bordo e sem cúspides. Os três pontos cônicos têm ordens distintas, logo qualquer homeomorfismo de orbifold os preserva individualmente.

Kolbe–Evans, Proposição 2, estabelece que todo automorfismo do grupo de um orbifold compacto sem bordo, elementos hiperbólicos de bordo ou puncturas é realizado geometricamente. Para a assinatura \((0;2,3,\Delta)\), a componente preservadora de orientação do grupo de classes de mapeamento é trivial: a esfera com três pontos cônicos distintos não admite permutação não trivial desses pontos. A componente reversora tem ordem dois.

A análise local do gerador elíptico confirma que um homeomorfismo preservador de orientação não pode trocar o gerador por potência primitiva arbitrária: a conjugação local preserva o número de rotação; a reversão de orientação o inverte. A ação em \(H^2(\Gamma_\Delta;\mathbb Z)\) calculada nas Etapas 542 e 548 é, portanto, \(+I\) ou \(-I\).

O núcleo é o centro característico \(A=\langle h\rangle\cong\mathbb Z\), e
\[
\operatorname{Aut}(\mathbb Z)=\{\pm1\}.
\]
A inversão do núcleo também age por \(-I\). As duas ações, separadamente, geram apenas
\[
\boxed{\{+I,-I\}}
\]
na cohomologia. A composição de duas inversões pode ser a identidade; não são quatro ações distintas.

Logo, para a família hiperbólica, a órbita conjunta de sinal é necessária e suficiente para isomorfismo abstrato dos grupos totais, desde que \(\Delta\) seja o mesmo. A recuperação de \(\Delta\) a partir do quociente e de \(P=|p|\) a partir dos invariantes do grupo é uma etapa lógica separada, já registrada nas Etapas 534 e 543.

## 6. Auditoria do regime euclidiano \(\Delta=6\)

O quociente \(\Gamma_6\) é o grupo cristalográfico orientado \(p6\):
\[
1\to\Lambda\cong\mathbb Z^2\to\Gamma_6\to C_6\to1.
\]
Pelo segundo teorema de Bieberbach, todo automorfismo abstrato de um grupo cristalográfico é realizado por conjugação afim. Para a representação hexagonal, o normalizador linear é
\[
N_{GL_2(\mathbb Z)}(\langle R\rangle)
=\langle R,S\rangle\cong D_{12},
\]
e o centralizador é \(\langle R\rangle\cong C_6\). Como os elementos de \(C_6\) correspondem a automorfismos internos, resulta
\[
\operatorname{Out}(\Gamma_6)\cong C_2.
\]
A reflexão \(S\) age por \(-I\) no cokernel \(H^2(\Gamma_6;\mathbb Z)\cong\mathbb Z_6\oplus\mathbb Z\), conforme a identidade integral da Etapa 551. O núcleo total é o centro característico \(\langle h\rangle\cong\mathbb Z\), cujos automorfismos também são apenas \(\pm1\).

Assim, a órbita conjunta é novamente a órbita de sinal e é necessária e suficiente para isomorfismo dos grupos totais desta família euclidiana. O caso \(p=0,q=\pm1\) continua sendo uma única inclinação não orientada e uma única órbita.

## 7. Quadro comparativo das quatro relações

| Relação | Dados que devem ser preservados | Critério |
|---|---|---|
| Equivalência estrita | núcleo e quociente com identificações fixas | igualdade da classe em \(H^2\) |
| Equivalência com automorfismo do núcleo | quociente fixo; núcleo pode ser reidentificado | órbita de \(\operatorname{Aut}(A)\) |
| Equivalência com automorfismos das extremidades | núcleo e quociente podem ser reidentificados | órbita de \(\operatorname{Aut}(A)\times\operatorname{Aut}(Q)\) |
| Isomorfismo abstrato do grupo total | nenhuma identificação externa fixada | coincide com a órbita anterior quando o núcleo é característico e a classificação de extensões se aplica |

A última linha é uma conclusão específica da família auditada. Não é um teorema universal sobre extensões centrais arbitrárias.

## 8. Auditoria de suficiência e limites

As suficiências das Etapas 550 e 551 estão corretas sob as hipóteses explícitas: mesma assinatura \(\Delta\), centro característico igual ao núcleo infinito, ação de \(\operatorname{Out}(Q)\) por sinal e classificação de extensões centrais por \(H^2\). A construção de um isomorfismo total não precisa ser uma palavra explícita nas apresentações: a classificação cohomológica fornece o mapa de extensões que realiza os automorfismos escolhidos nas extremidades.

A suficiência esférica das Etapas 532–533 usa uma ação diferente: a unidade do núcleo finito atua transitivamente sobre os geradores de \(C_m\). Não se deve transportar para o regime esférico a fórmula hiperbólica/euclidiana de ação por sinal sem justificar.

Limites mantidos:
- \(\Delta=1\): grupo cíclico, fora da extensão binária usada nesta etapa;
- \(\Delta=0\): cirurgia paralela à fibra, grupo \(C_2*C_3\), já tratada separadamente na Etapa 553;
- nenhuma conclusão aqui classifica homeomorfismos das variedades preenchidas;
- a prova da forma do centro e a identificação dos grupos quocientes dependem das etapas topológicas anteriores; o presente verificador não as substitui.

## 9. Verificação computacional

O script associado:
- verifica a sobrejetividade da redução de unidades \((\mathbb Z/n)^\times\to(\mathbb Z/m)^\times\) nos casos esféricos relevantes;
- enumera os parâmetros primitivos dos regimes \(\Delta=6\) e \(\Delta\ge7\);
- verifica a separação das órbitas quando os dois sinais são admissíveis;
- confirma a composição das duas ações de sinal;
- testa separadamente a exceção \(p=0,\Delta=6\).

As provas gerais são algébricas e cohomológicas. Os testes finitos são auditorias de implementação, não provas de completude de automorfismos.

## Referências cotejadas

- K. S. Brown, *Cohomology of Groups*, Graduate Texts in Mathematics 87, Springer, 1982, cap. IV, §3, especialmente Teorema 3.12. Classifica extensões de um grupo por um módulo abeliano fixado por \(H^2\), com equivalência que preserva as identificações das extremidades. DOI: [10.1007/978-1-4684-9327-6](https://doi.org/10.1007/978-1-4684-9327-6).
- B. Kolbe e M. E. Evans, “Isotopic tiling theory for hyperbolic surfaces”, *Geometriae Dedicata* 212 (2021), 177–204. Proposição 2, p. 22 do PDF: automorfismos de grupos de orbifolds compactos sem bordo hiperbólico ou cúspides são realizados geometricamente. DOI: [10.1007/s10711-020-00554-2](https://doi.org/10.1007/s10711-020-00554-2).
- K. Dekimpe et al., “The Reidemeister zeta function of crystallographic groups”, *Journal of Algebra* 533 (2020), para o segundo teorema de Bieberbach e a realização afim de automorfismos de grupos cristalográficos. [Preprint](https://arxiv.org/abs/1709.07649).
- A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002, §3.1, para a naturalidade das construções cohomológicas; a classificação específica de extensões é referida a Brown.

## Conclusão

A classificação das Etapas 532–551 distingue corretamente equivalência estrita, equivalência após automorfismos das extremidades e isomorfismo abstrato dos grupos totais, desde que a característica do núcleo seja explicitada. No regime esférico, a ação de unidades do núcleo finito é transitiva sobre as classes cirúrgicas geradoras. Nos regimes euclidiano e hiperbólico, as ações do quociente e do núcleo são ambas por sinal, e sua órbita conjunta é exatamente a órbita de sinal já utilizada. Não foi encontrada uma contradição matemática nos critérios de suficiência; foi encontrada e corrigida uma lacuna de exposição: as identificações fixas e as ações nas extremidades precisavam ser separadas formalmente.

## Próxima etapa

Etapa 560: auditoria independente da reconstrução dos invariantes \(\Delta\) e \(P=|p|\) a partir do grupo total, incluindo a fronteira esférica \(\Delta=1\), a transição para \(\Delta=2\), e os regimes euclidiano/hiperbólico. Verificar se os invariantes usados nas Etapas 552–553 distinguem todos os parâmetros antes de consolidar o teorema global de isomorfismo.

## Homologação

CI aprovada: execução `49625661633`, job `verify` concluído com `success`. O verificador conferiu a ação de unidades no núcleo finito, as órbitas primitivas nos regimes euclidiano e hiperbólico e a composição das ações de sinal.
