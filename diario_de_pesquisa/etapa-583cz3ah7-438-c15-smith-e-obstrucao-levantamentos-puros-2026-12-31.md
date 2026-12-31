# Etapa 583-CZ.3-AH.7.438-C15 — forma de Smith da avaliação ciclotômica e obstrução aos levantamentos puros

**Data:** 31/12/2026  
**Branch:** `main`  
**Escopo:** formalização técnica e verificação exata das seções 30.16–30.17 já inseridas no capítulo 30.

## 1. Pergunta

A AH.7.436 fornece uma unidade integral normalizada para a direção \(\eta_4\). As direções \(\eta_2\) e \(u_5\) foram testadas contra levantamentos com avaliações puras nos fatores ciclotômicos, inclusive após ajustes por raízes da unidade. Esta etapa organiza a obstrução em termos do cokernel integral do mapa de avaliação.

Considere
\[
\mathcal E:R=\mathbb Z[t]/(t^{15}-1)\longrightarrow
\mathcal O_1\oplus\mathcal O_3\oplus\mathcal O_5\oplus\mathcal O_{15},
\]
onde \(\mathcal O_d=\mathbb Z[t]/(\Phi_d(t))\), e use em cada fator a base das potências de \(t\) de grau menor que \(\varphi(d)\).

## 2. Matriz integral e forma normal de Smith

A matriz \(M\) de \(\mathcal E\), relativa à base \(1,t,\ldots,t^{14}\) no domínio e às bases ciclotômicas concatenadas no contradomínio, tem
\[
\boxed{\det M=30375=3^5\cdot5^3.}
\]
Sua forma normal de Smith tem fatores invariantes
\[
\boxed{1,1,1,1,1,1,1,1,1,1,3,3,15,15,15.}
\]
Consequentemente,
\[
\boxed{\operatorname{coker}(\mathcal E)
\cong (\mathbb Z/3)^2\oplus(\mathbb Z/15)^3,}
\]
de ordem 30375. A avaliação é um isomorfismo sobre \(\mathbb Q\), mas não é unimodular sobre \(\mathbb Z\). A forma de Smith quantifica precisamente a obstrução global de integralidade.

## 3. Teste de levantamentos puros com todas as raízes

Para cada fator de condutor \(d\in\{1,3,5,15\}\), permitimos o ajuste independente por qualquer raiz \(\pm\zeta_d^k\), com \(0\le k<d\). Há
\[
(2\cdot1)(2\cdot3)(2\cdot5)(2\cdot15)=3600
\]
tuplas de ajustes.

### Direção \(\eta_2\)

O alvo puro é \((1,1,1,\eta_2)\), ajustado por todas as 3600 tuplas. A inversa racional de \(M\) produz os coeficientes do único polinômio candidato de grau menor que 15. A enumeração exata dá:
- 0 levantamentos integrais;
- denominador mínimo 3 em 300 casos;
- denominador mínimo 15 em 3300 casos.

### Direção \(u_5\)

O alvo puro é \((1,1,u_5,1)\), também ajustado por todas as 3600 tuplas. O resultado é:
- 0 levantamentos integrais;
- denominador mínimo 15 em todos os 3600 casos.

Logo, nem \(\eta_2\) nem \(u_5\), isoladamente, admite levantamento integral com avaliações puras nos demais componentes, mesmo após qualquer ajuste independente por raízes da unidade.

A família de ajustes testada é maior que a família de ajustes necessariamente compatíveis com as colagens internas. Portanto, a ausência de solução nessa família ampliada é uma obstrução suficiente para os levantamentos puros.

## 4. O que não se conclui

A obstrução não exclui:
- levantamentos integrais de combinações mistas \(\eta_2^a\eta_4^b u_5^c\);
- levantamentos cujas outras componentes não sejam raízes da unidade;
- unidades globais cuja imagem ciclotômica não seja uma direção pura;
- uma base integral de \(\operatorname{Wh}(C_{15})\) obtida por combinações não diagonais.

Além disso, integralidade de um levantamento não bastaria para provar que ele é uma unidade: a inversibilidade em \(R\) teria de ser verificada separadamente.

A unidade \(U_4=\eta_4-N\) da AH.7.436 continua sendo um levantamento integral explícito da direção \(\eta_4\), com augmentation 1. Esta etapa não altera esse fato.

## 5. Verificação exata

O cálculo foi reproduzido com aritmética racional exata:
- determinante por eliminação de Bareiss;
- forma de Smith da matriz inteira;
- inversão racional de \(M\);
- enumeração integral das 3600 escolhas de raízes para cada uma das duas direções.

Resultados:
\[
\begin{array}{c|c|c|c}
\text{alvo}&\text{ajustes}&\text{levantamentos integrais}&\text{denominadores}\
\hline
\eta_2&3600&0&3:300,\;15:3300\\
u_5&3600&0&15:3600
\end{array}
\]
Não houve CI remota nesta etapa. O arquivo `verificadores/ah7439_c15_root_twist_lifts.py` já existente no repositório implementa a enumeração exata; a presente etapa acrescenta a forma de Smith como descrição estrutural do cokernel.

## 6. Próxima questão matemática

O próximo problema útil não é repetir os testes puros. É determinar o sub-reticulado de expoentes \((a,b,c)\in\mathbb Z^3\) para o qual combinações
\[
\eta_2^a\eta_4^b u_5^c
\]
admitem algum levantamento integral após ajustes compatíveis por raízes da unidade. Em seguida, será necessário testar quais desses levantamentos são unidades de \(R\) e calcular o índice do subgrupo gerado no grupo de Whitehead.

A base integral de \(\operatorname{Wh}(C_{15})\) e as coordenadas globais da torção continuam em aberto.

## 7. Encadeamento editorial

Formaliza as afirmações das seções 30.16–30.17 do capítulo 30. A conclusão é uma obstrução a levantamentos **puros**, não uma obstrução a todas as combinações das três direções reais. Não se afirma que o cokernel da avaliação, isoladamente, seja o grupo de Whitehead.
