# 39. Caso C15: resultados algébricos e lacuna topológica

**Estado:** síntese editorial de trabalho baseada no capítulo técnico 30, nas etapas AH.7.432, AH.7.443–450-C15 e AH.7.446-C15, além das correções posteriores até AH.7.829. Este texto não substitui o acervo técnico nem amplia seus resultados.

## 39.1. Motivação e contexto

O grupo cíclico de ordem 15 é o primeiro caso composto nesta sequência de exemplos. A fatoração racional de \(t^{15}-1\) em fatores ciclotômicos não produz uma decomposição integral direta de \(\mathbb Z[C_{15}]\): as congruências entre componentes são parte essencial da estrutura. Por isso, os quadrados de pullback e as sequências de Mayer–Vietoris são ferramentas naturais para estudar unidades e grupos \(K\).

O objetivo desta síntese é separar três objetos que não devem ser identificados sem argumento: (i) a unidade residual de um representante algébrico em \(\mathbb Z[C_{15}]\); (ii) a classe correspondente em \(Wh(C_{15})\); (iii) a torção da colagem geométrica original que motivou o estudo.

## 39.2. Anel de grupo e colagens integrais

Ponha \(R=\mathbb Z[C_{15}]\cong\mathbb Z[t]/(t^{15}-1)\). A fatoração
\[
t^{15}-1=\Phi_1(t)\Phi_3(t)\Phi_5(t)\Phi_{15}(t)
\]
organiza componentes racionais e ciclotômicas, mas não autoriza um produto direto integral. O capítulo técnico 30 constrói quadrados de pullback e estuda as colagens externas e internas. Entre os anéis residuais externos documentados estão
\[
C_0\cong\mathbb F_3\times\mathbb F_{81},
\]
e a colagem interna relevante usa \(D\cong\mathbb F_{25}\).

Para um quadrado de Milnor \(P=A\times_C B\), a sequência de Mayer–Vietoris contém
\[
K_1(P)\longrightarrow K_1(A)\oplus K_1(B)
\xrightarrow{\Delta}K_1(C)\xrightarrow{\partial}K_0(P).
\]
Não se pode substituir \(K_1(P)\) pelo produto dos grupos dos blocos sem controlar a imagem e o núcleo do mapa de diferença.

## 39.3. Fronteira externa e classe projetiva

A auditoria técnica corrigiu a imagem da aplicação externa. O resultado registrado é
\[
\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\,\operatorname{im}\Delta\,|=80,
\]
com \(y=1+x\in\mathbb F_{81}^\times\), de ordem 40. O quociente residual é de ordem 2. O elemento \(u=(1,1-x)\) representa o coset não trivial e determina, pela construção de colagem de Milnor, um módulo projetivo \(P_u\) cuja classe \([P_u]-[R]\) é o elemento não nulo da imagem da fronteira em \(K_0(R)\).

**Limite:** essa classe de \(K_0(R)\) não é a torção de Whitehead da colagem geométrica original. A existência da fronteira externa não identifica, por si só, o mapa topológico.

## 39.4. Unidade residual e grupo de Whitehead algébrico

Para o representante de multiplicador \(a=4\), o acervo técnico registra uma unidade residual \(F_3^{(4)}\in R^\times\). A etapa AH.7.432 demonstra sua classe não trivial e de ordem infinita em \(Wh(C_{15})\). A etapa AH.7.446-C15 constrói quatro unidades integrais \(V_1,\ldots,V_4\), com inversos explícitos, e identifica uma base integral
\[
Wh(C_{15})\cong\mathbb Z^4
\]
sob as descrições de unidades e os teoremas clássicos indicados no registro. Nessa base,
\[
[F_3^{(4)}]=(0,2,0,-3),\qquad
[F_3^{(4)}]^{-1}=(0,-2,0,3).
\]
O registro fornece a identidade \(F_3^{(4)}=t^3U_4\), com \(U_4=V_2^2V_4^{-3}\); o fator \(t^3\) é trivial no quociente de Whitehead.

A etapa AH.7.449-C15 calcula a ação dos multiplicadores admissíveis \(1,4,11,14\) na base. Para \(4\) e \(11\), a matriz \(M\) satisfaz \(M^2=I\), e o vetor da torção é antissimétrico: \(Mv=-v\), para \(v=(0,-2,0,3)\). A fórmula de composição é a identidade de cociclo
\[
\tau_{gh}=\tau_g+M_g\tau_h.
\]
AH.7.450-C15 calcula \(H^1(G,Wh(C_{15}))\cong\mathbb Z/2\) para a ação específica \(G=\{1,4,11,14\}\) e mostra que o cociclo geométrico considerado é cohomologicamente trivial. Isso não anula a torção individual \(v\), que continua não nula e de ordem infinita no reticulado.

## 39.5. Extensões e modelos auxiliares

A etapa AH.7.452-C15 constrói representantes abstratos para classes de \(H^2(G,L)\cong(\mathbb Z/2)^4\), com \(L=Wh(C_{15})\) e a ação fixada. São extensões algébricas compatíveis com as relações indicadas. Não se demonstrou que essas extensões sejam grupos fundamentais de variedades, grupos de deck ou grupos de autoequivalências geométricas.

O capítulo técnico 30 também registra estudos dos modelos auxiliares \(M_1,M_2,M_3\), de seus levantamentos e de extensões de automorfismos. As conclusões sobre cisão e testemunhas D8/S4 aplicam-se aos modelos e níveis explicitamente cobertos. As enumerações de reflexões e seções são limitadas pelas janelas declaradas, por exemplo \(|U_{ij}|\leq2\), e não classificam todas as seções. As erratas nas seções 30.329–30.335 substituem interpretações anteriores de certas fibras; a distribuição corrigida de 1024 seções em \(M_2/M_3\), \(k=1\), tem quatro classes com multiplicidade 256 cada, apenas na janela finita indicada.

## 39.6. A lacuna topológica

O capítulo técnico 30.336 declara explicitamente que a identificação da colagem integral original C15 com os modelos algébricos auxiliares não foi demonstrada. Consequentemente, não se pode atribuir à colagem original a unidade residual, as extensões auxiliares, as conjugações matriciais ou as contagens finitas como se fossem seu mapa celular.

Para resolver a questão topológica, será necessário:
1. identificar os complexos celulares da colagem geométrica original;
2. construir o mapa celular correspondente e explicitar o homomorfismo de grupos fundamentais;
3. fixar bases, orientações, levantamentos e convenções;
4. construir e auditar o cone do mapa;
5. calcular a classe de torção e demonstrar sua identificação com o elemento de \(Wh(C_{15})\) estudado algebricamente.

Até que essa cadeia de identificação seja construída, a torção da colagem geométrica original permanece **em aberto**. A não trivialidade de \([F_3^{(4)}]\) é um resultado algébrico sobre o representante documentado, não uma solução automática do problema topológico motivador.

## 39.7. Classificação epistemológica

- **Demonstrado algebricamente nos registros citados:** a imagem externa corrigida e sua fronteira de ordem 2; a unidade residual de multiplicador 4 e sua classe não trivial de ordem infinita; a base integral de \(Wh(C_{15})\) e as coordenadas \((0,2,0,-3)\), condicionadas às descrições de unidades e aos teoremas usados; a ação dos multiplicadores e a identidade de cociclo; o cálculo cohomológico de \(H^1\) para a ação específica.
- **Verificado computacionalmente:** identidades polinomiais, inversos integrais, determinantes, congruências e relações de cociclo reportadas pelos verificadores AH correspondentes. As verificações computacionais certificam as identidades codificadas, não a identificação topológica.
- **Condicional / de escopo restrito:** conclusões de cisão e existência de seções nos modelos auxiliares \(M_1\)–\(M_3\) e níveis efetivamente verificados; distribuições finitas dentro das janelas de busca declaradas.
- **Em aberto:** identificação da colagem geométrica original com os modelos algébricos; construção do mapa celular original e cálculo de sua torção; classificação exaustiva das seções fora das janelas finitas.

## 39.8. Proveniência e leitura do acervo

A fonte técnica extensa é o Capítulo 30 — Colagem integral de \(\mathbb Z[C_{15}]\) e fronteira externa, atualmente com seções até 30.336. Para os resultados específicos, consultar:
- AH.7.432: não trivialidade e ordem infinita da classe residual;
- AH.7.443–444-C15: auditoria das unidades reais e imagem externa;
- AH.7.446-C15: base integral e coordenadas da unidade residual;
- AH.7.447–450-C15: multiplicadores, ação, cociclo e \(H^1\);
- AH.7.452-C15: representantes de extensões em \(H^2\);
- AH.7.824–829-C15 e seções 30.329–30.335: correções de escopo e classificação finita de reflexões/seções;
- seção 30.336: limite topológico da colagem original.

Referências clássicas usadas no acervo: H. Bass, *Algebraic K-Theory* (1968), cap. XII, §8.3; J. F. Davis e P. Kirk, *Lecture Notes in Algebraic Topology*; J. Milnor, “Whitehead Torsion” (1966); R. Kučera, *Circular units in a cyclotomic field*; R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4. A revisão bibliográfica final deve confirmar edição, paginação e hipóteses de cada resultado antes de submissão.

**Estado editorial:** síntese de trabalho; não aprovada para submissão.
