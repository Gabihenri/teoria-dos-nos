# Etapa 583-CZ.3-AH.7.427 — redução explícita das raízes de unidade de \(\mathcal O_{15}\) na colagem de C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

Completar a parte de torção da descrição de \(K_1(B)\) da etapa AH.7.426. Calculamos a redução do subgrupo \(\mu_{30}\subset\mathcal O_{15}^{\times}\) nos dois corpos finitos envolvidos, \(D=\mathbb F_{25}\) e \(C_0=\mathbb F_3\times\mathbb F_{81}\). O ponto decisivo é verificar se a imagem de \(\zeta_{15}\) em \(\mathbb F_{81}^{\times}\) amplia o subgrupo já produzido pelas unidades anteriores.

## 2. Redução em \(D=\mathbb F_{25}\)

Seja \(s\) a imagem de \(\zeta_3\) em \(D\). A compatibilidade do quadrado interno identifica a imagem de \(\zeta_{15}\) com \(s\), pois \(\zeta_{15}^{5}=\zeta_3\) e a redução correspondente preserva essa relação. A imagem de \(-1\) é \(-1\). Portanto
\[
\overline{\mu_{30}}=\langle -1,s\rangle
\cong C_6=\overline{\mu_6}.
\]
Assim, o fator de raiz da unidade \(\mu_{30}\) não cria obstrução adicional de compatibilidade em \(D\): cada imagem de \(\zeta_{15}^{k}(-1)^e\) pode ser igualada pela unidade \(s^k(-1)^e\) da componente \(\mathcal O_3\).

Já a unidade real \(u_5=1+t^3+t^{-3}\), cuja redução em \(D\) é 3, não pertence a esse subgrupo de ordem 6 quando tomada com expoente ímpar: \(\langle -1,s\rangle\cap\mathbb F_5^{\times}=\{\pm1\}\), enquanto 3 e 2 não são \(\pm1\) em \(\mathbb F_5\). Logo, para o produto \(\zeta_{15}^{k}(-1)^e u_5^n\prod\eta_j^{m_j}\) satisfazer a colagem, é necessário que \(n\) seja par. As unidades \(\eta_j\) reduzem a 1 em \(D\), como indicado pelos cálculos anteriores das reduções ciclotômicas.

## 3. Redução em \(\mathbb F_{81}\): cálculo exato

Trabalhamos em
\[
\mathbb F_{81}=\mathbb F_3[x]/(1+x+x^2+x^3+x^4),
\qquad y=1+x.
\]
As reduções já obtidas dão \(\operatorname{ord}(y)=40\), e \(x\) tem ordem 5. Para decidir se a raiz \(x\) acrescenta uma nova direção ao subgrupo gerado por \(y\), fazemos a potência em aritmética polinomial módulo 3 e módulo \(1+x+x^2+x^3+x^4\). O cálculo exato fornece
\[
\boxed{y^{32}=x.}
\]
Portanto \(x\in\langle y\rangle\); mais precisamente, a imagem da raiz \(\zeta_{15}\) em \(\mathbb F_{81}\) já pertence ao subgrupo cíclico de ordem 40 gerado por \(y\). A hipótese de que a raiz pudesse duplicar esse subgrupo e gerar \(\mathbb F_{81}^{\times}\) é falsa.

Uma verificação independente da igualdade pode ser feita por multiplicação sucessiva dos polinômios de grau menor que 4, reduzindo a cada passo \(x^4=-1-x-x^2-x^3\) em característica 3. O resultado final é exatamente o polinômio \(x\), sem aproximação numérica.

## 4. Consequência para a imagem em \(K_1(C_0)\)

A unidade \(1+t\in B\) reduz a \((2,y)\). A unidade \(-1\) reduz a \((2,-1)\). Como \(y^{20}=-1\), o produto dessas imagens fornece \((1,-y)=(1,y^{21})\). Como \(\gcd(21,40)=1\), obtemos \((1,y)\) no subgrupo gerado. A unidade \(-1\) também permite separar a primeira coordenada, produzindo \((2,1)\). Logo a imagem conhecida contém
\[
\mathbb F_3^{\times}\times\langle y\rangle,
\qquad
|\mathbb F_3^{\times}\times\langle y\rangle|=2\cdot40=80.
\]
A redução de \(\zeta_{15}\) é \((1,x)=(1,y^{32})\), portanto já pertence a esse subgrupo e não o amplia. As raízes de unidade \(\mu_{30}\), consideradas em conjunto com as unidades já usadas, não removem o índice 2 que separa esse subgrupo de \(K_1(C_0)\), cuja ordem é 160.

**Cuidado lógico:** o cálculo demonstra que as raízes de unidade não ampliam o subgrupo conhecido. Não demonstra, por si só, que nenhuma outra unidade de \(\mathcal O_{15}\) amplia a imagem. A imagem total de \(K_1(B)\) só pode ser declarada igual ao subgrupo de ordem 80 depois de controlar uma família geradora completa de \(\mathcal O_{15}^{\times}\) e suas reduções simultâneas.

## 5. Classificação

- **Demonstrado por cálculo exato:** \(y^{32}=x\) em \(\mathbb F_{81}\); a imagem de \(\zeta_{15}\) está em \(\langle y\rangle\).
- **Demonstrado estruturalmente:** a redução de \(\mu_{30}\) em \(D\) coincide com a imagem de \(\mu_6\); não impõe condição nova além da compatibilidade já descrita.
- **Consequência:** a inclusão conhecida em \(K_1(C_0)\) continua tendo ordem 80; o fator de raiz da unidade não a amplia.
- **Em aberto:** provar que a imagem total de \(K_1(B)\) é exatamente essa; determinar a aplicação de fronteira e a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

Não houve execução de CI remota nesta etapa. O cálculo finito foi feito por aritmética polinomial exata, não por aproximação numérica.

## 6. Próximo passo

Controlar uma família geradora completa das unidades de \(\mathcal O_{15}\), incluindo a relação entre unidades totais e unidades do subcampo real, e calcular suas reduções simultâneas em \(D\) e \(C_0\). Só então será legítimo decidir se a imagem de \(K_1(B)\) tem ordem 80 ou 160.
