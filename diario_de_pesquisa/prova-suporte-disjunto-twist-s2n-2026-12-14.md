# Prova geométrica por suporte disjunto para s_{2n}(0) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** prova geométrica para representantes da família, condicionada apenas à identificação do twist como suportado na região dos dois punctures inferiores; não calcula graduação.

## 1. Dado geométrico publicado

Na Figura 5(a)–(c) de Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, aparecem:
- \(s_2(0),s_4(0),s_6(0)\) na região superior da esfera quatro-pontuada;
- \(r_1(0),r_2(0),r_3(0)\) na região inferior;
- a linha equatorial separando as duas regiões.

A legenda afirma que \(r_n(0)\) é invariante pelo Dehn twist que intercambia os dois punctures inferiores. A Definition 2.4 define \(s_{2n}(0)\) pela família de lifts da Figura 5(d), e os casos \(n=1,2,3\) são ilustrados em 5(a)–(c).

## 2. Lema de suporte

Seja \(C\subset S^2_{4,*}\) uma curva simples fechada que separa os dois punctures inferiores dos punctures superiores e do puncture especial. Seja \(A\) um anel fechado em torno de \(C\), suficientemente estreito para ser disjunto de uma curva \(\gamma\) contida no disco superior complementar.

Um Dehn twist \(T_C\) pode ser representado por um homeomorfismo apoiado em \(A\), isto é, igual à identidade fora de \(A\). Portanto, se \(\gamma\cap A=\varnothing\), então
\[
T_C|_\gamma=\operatorname{id}_\gamma
\quad\text{e, em particular,}\quad
T_C(\gamma)=\gamma
\]
como curvas parametrizadas, não apenas como classes de isotopia.

## 3. Aplicação à família especial

A Figura 5(a)–(c) coloca os representantes \(s_{2n}(0)\) no disco superior, do lado oposto aos dois punctures inferiores. O twist que atua apenas na região dos punctures inferiores admite representante com suporte num anel em torno da curva separadora, fora desse disco superior.

Assim, para os representantes desenhados,
\[
T_C(s_{2n}(0))=s_{2n}(0).
\]

O argumento é uniforme em \(n\): não depende do número de punctures que aparecem no lift, nem do comprimento \(2n\), apenas do fato de a família estar contida no disco superior. Não é necessário calcular interseções, palavras de grupo fundamental ou deslocamentos de lifts.

## 4. Alcance e ressalvas

1. A conclusão geométrica é válida para o Dehn twist cujo suporte pode ser escolhido na região inferior/anel separador, como descrito acima. Se a expressão “twist que intercambia os dois punctures inferiores” estiver sendo usada para outro mapping class, sua identificação deve ser conferida.
2. A igualdade é de representantes geométricos para a escolha de suporte indicada; logo implica igualdade de classes de isotopia relativa aos punctures.
3. A prova não usa nem estabelece a invariância de \(r_n(0)\); é independente da observação da legenda sobre a família racional.
4. A prova não calcula shift absoluto de bigraduação. Se o homeomorfismo é literalmente identidade numa vizinhança da curva e dos dados locais, isso fornece uma identificação geométrica natural, mas a graduação da representação por arcos parametrizadores ainda deve ser conferida conforme as convenções de \(\widetilde{\mathrm{Kh}}\).
5. A identificação matricial do mapping class com \(D_0\) ou \(D_0^{-1}\) depende da orientação da curva e da convenção de base. A conclusão de suporte disjunto vale para ambos os sentidos do twist.

## 5. Consequência

A pergunta geométrica sobre \(s_{2n}(0)\) deixa de exigir um cálculo geral no recobrimento: basta confirmar que o mapping class pretendido é o twist localizado nos dois punctures inferiores. Sob essa identificação, a família especial é fixada por suporte disjunto.

A questão remanescente principal passa a ser a graduação: determinar se a ação induzida no modelo de multicurvas bigraduadas é exatamente sem shift, e não apenas geometricamente fixa.

## Referência

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C., *Cosmetic operations and Khovanov multicurves*, Mathematische Annalen 389 (2024), Figura 5, legenda, Definition 2.4 e Theorem 2.5, DOI 10.1007/s00208-023-02697-5.
