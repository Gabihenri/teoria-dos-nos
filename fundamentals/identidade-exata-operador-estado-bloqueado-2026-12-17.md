# Identidade exata do operador no estado bloqueado

**Data:** 17/12/2026  
**Escopo:** fechar a parte algébrica da resposta do estado bloqueado, sem pressupor que as identificações geométricas G1/C4 já estejam provadas.

## 1. Dados e convenção

Usamos
\[
x^{-2}V_+-x^2V_-=pV_0,\qquad p=x-x^{-1},
\]
e o estado de suavização do crossing-semente
\[
H=-x-x^5.
\]
A família residual ordinária, indexada por \(m\ge0\), tem
\[
R_0=1,\qquad R_{m+1}=x^4R_m+px^2H.
\]
Defina
\[
D=x^4-1+px^2H.
\]
Como
\[
px^2H=(x^2-1)(-1-x^4),
\]
segue
\[
\boxed{D=(x^2-1)(1-x^6)=x^2+x^6-x^8-1\ne0.}
\]

## 2. Solução fechada e diferença finita

A recorrência dá, por indução,
\[
\boxed{R_m=1+D\sum_{j=0}^{m-1}x^{4j}.}
\]
Em particular,
\[
R_{m+1}-R_m=Dx^{4m}.
\]
A forma espectral equivalente é
\[
R_m=A+B x^{4m},\qquad
B=\frac{D}{x^4-1}=\frac{1-x^6}{x^2+1}\ne0,
\]
\[
A=1-B=\frac{x^2(x^4+1)}{x^2+1}.
\]
A fração é uma identidade em \(\mathbb Q(x)\); a expressão finita anterior mostra que cada \(R_m\) continua sendo um polinômio de Laurent com coeficientes inteiros.

## 3. Resposta do estado bloqueado

A identidade de skein pareada nos dois clasps, com orientação fixa, é
\[
V_{-+}+V_{+-}=x^{-4}V_{++}+x^4V_{--}-p^2V_{00}.
\]
Se as reduções diretas G1 e a identificação de double-smoothing C4/G4 forem válidas, então
\[
T_m=C-p^2R_m,\qquad
C=x^{-4}V_{++}+x^4V_{--}-V_{+-},
\]
onde os três termos de \(C\) são independentes de \(m\) para a paridade fixada. Portanto, sem calcular o polinômio completo \(C\),
\[
\boxed{T_{m+1}-T_m=-p^2D\,x^{4m}.}
\]
Como \(p^2D\ne0\), o canal de crescimento do estado bloqueado não desaparece. O escalar do host \(V_{\rm host}=1\) fixa o valor inicial \(R_0\), mas não força \(B=0\).

## 4. Consequência de grau e teto

Para \(L=2m-1\), o residual tem grau JVP \(2L+5\) e coeficiente líder \(b_{2L+5}=-1\). Multiplicar por \(-p^2\) dá
\[
\deg_p(-p^2R_m)=2L+7,\qquad b_{2L+7}=+1.
\]
No host trevo não minimal com \(n=3,\ell=1\), o artigo usa
\[
B_{\rm host}=3n+\ell-1=9,\qquad \widehat B=20.
\]
As três reduções diretas citadas na auditoria externa deixam no máximo \(n+1=4\) crossings e \(\ell+2=3\) componentes, o que fornece o teto diagramático conservador
\[
3(n+1)+(\ell+2)-1=14.
\]
Multiplicar por \(x^{\pm4}\) aumenta o grau JVP em no máximo quatro, logo \(\deg_p C\le18\), **desde que essas três reduções geométricas estejam corretas**. Para \(L=7\), \(2L+7=21>18\), e o coeficiente \(b_{21}=+1\) não pode ser cancelado por \(C\). Isso excede o limiar \(\widehat B=20\).

## 5. Verificação computacional

O script scripts/verify_residual_twist_degree_obstruction.py agora verifica:
- a solução finita \(R_m=1+D\sum x^{4j}\);
- a diferença \(R_{m+1}-R_m=Dx^{4m}\);
- a diferença do estado bloqueado \(-p^2Dx^{4m}\);
- os graus e coeficientes líderes JVP para comprimentos ímpares.

Os testes usam \(m=0,\ldots,9\), além dos comprimentos longos. Eles certificam as identidades algébricas da recorrência fornecida; não certificam os movimentos G1 nem a identificação geométrica C4/G4.

## 6. Limites e próxima obrigação geométrica

A derivação da resposta do operador é agora fechada condicionalmente. A questão em aberto é topológica, não algébrica: reproduzir diretamente das figuras do artigo (i) as três reduções clasp-canceláveis de G1 e (ii) a igualdade relativa à fronteira entre o double-smoothing da máquina e o twist residual ordinário em C4/G4. A auditoria externa descreve esses movimentos, mas este repositório ainda não dispõe de uma transcrição independente de seus portos.

Não se conclui que o teorema principal de detecção do unknot seja falso. O resultado atinge a validade conjunta das identificações locais necessárias ao pacote de compressão, se a transcrição externa estiver correta.
