# AH.7.566-C15 — classificação das extensões centrais por \(C_2\) e identificação com \(H^2\)

**Data:** 31/12/2026

## Pergunta

AH.7.529–565 construiu e auditou um ansatz de apresentações centrais de classe dois e sua ação de mudança de levantamento. AH.7.565 determinou os estabilizadores e explicou as contagens de órbitas. Esta etapa resolve a lacuna conceitual restante: provar que essas órbitas classificam exatamente as extensões centrais de \(\Gamma_i\) por \(C_2\), isto é, os elementos de \(H^2(\Gamma_i;\mathbb F_2)\).

## 1. Grupo-base e apresentação

Pela AH.7.519, \(M_i\) é um espaço \(K(\Gamma_i,1)\), com
\[
\Gamma_i=\langle t_1,\ldots,t_4,s\mid
[t_i,t_j]=1,\quad st_js^{-1}=t^{He_j},\quad s^2=t^a\rangle.
\]
Aqui \(H^2=I\) e \(Ha=a\). A forma normal é \(t^v s^\epsilon\), com \(v\in\mathbb Z^4\) e \(\epsilon\in\{0,1\}\). Portanto
\[
H^2(\Gamma_i;\mathbb F_2)\cong H^2(M_i;\mathbb F_2).
\]

## 2. Toda extensão central produz os onze parâmetros

Considere uma extensão central arbitrária
\[
1\longrightarrow\langle z\rangle\cong C_2
\longrightarrow E\longrightarrow\Gamma_i\longrightarrow1.
\]
Escolha levantamentos \(\tilde t_j,\tilde s\) dos geradores. Como o núcleo é central e tem ordem dois, existem únicos \(c_{ij},b_j,q\in\mathbb F_2\) tais que
\[
[\tilde t_i,\tilde t_j]=z^{c_{ij}},\quad
\tilde s\tilde t_j\tilde s^{-1}=z^{b_j}\tilde t^{He_j},\quad
\tilde s^2=z^q\tilde t^a.
\]
Assim, toda extensão central por \(C_2\) aparece no ansatz de onze parâmetros; não se está supondo previamente que o ansatz seja completo.

## 3. Suficiência: cada tupla válida constrói uma extensão

Para \(c=(c_{ij})\), defina \(N_c\) com forma normal \((v,k)\in\mathbb Z^4\times\mathbb F_2\) e lei
\[
(v,k)(w,l)=(v+w,k+l+f_c(v,w)),\qquad
f_c(v,w)=\sum_{i<j}v_jw_i c_{ij}.
\]
O elemento \(z=(0,1)\) é central e tem ordem dois. As relações de comutador são exatamente \([t_i,t_j]=z^{c_{ij}}\).

Defina \(\varphi(z)=z\) e \(\varphi(t_j)=z^{b_j}t^{He_j}\). As verificações de AH.537 mostram que, quando os seis comutadores são preservados e \(H\in GL_4(\mathbb Z)\), \(\varphi\) é automorfismo de \(N_c\). As condições relacionais completas auditadas em AH.531 são precisamente
\[
\varphi^2=\operatorname{Inn}(t^a),\qquad \varphi(t^a)=t^a.
\]
Ponha \(u=z^qt^a\) e defina \(\alpha(1,1)=u\), com \(\alpha(0,0)=\alpha(0,1)=\alpha(1,0)=1\). A lei
\[
(n,\epsilon)(m,\delta)=
\bigl(n\varphi^\epsilon(m)\alpha(\epsilon,\delta),
\epsilon+\delta\pmod2\bigr)
\]
é associativa exatamente pelas duas identidades acima, como demonstrado estruturalmente em AH.539. Ela define um grupo \(E(c,b,q)\) com forma normal \(N_c\sqcup N_cs\). O quociente por \(\langle z\rangle\) é \(\Gamma_i\), e a forma normal garante que o núcleo é exatamente \(C_2\). Logo cada tupla aceita por AH.531 realmente define uma extensão central, não apenas uma apresentação formal.

## 4. Equivalência de extensões é exatamente a ação de gauge

Duas escolhas de levantamentos diferem por
\[
\tilde t'_j=z^{u_j}\tilde t_j,\qquad
\tilde s'=z^r\tilde s,
\qquad u\in\mathbb F_2^4,\ r\in\mathbb F_2.
\]
O parâmetro \(r\) não altera os dados porque \(z\) é central e \(z^2=1\). O cálculo dos três tipos de relator dá
\[
c'=c,\qquad b'=b+(I+H^T)u,\qquad q'=q+a^Tu,
\]
que é exatamente a ação auditada em AH.530, AH.532 e AH.565.

Reciprocamente, qualquer isomorfismo de extensões que induz a identidade no núcleo e no quociente envia cada levantamento escolhido a outro levantamento do mesmo gerador; a diferença é necessariamente um fator \(z^{u_j}\) ou \(z^r\). Portanto não há equivalências adicionais omitidas pela ação. As órbitas de gauge são precisamente as classes de equivalência de extensões centrais.

Pela classificação padrão de extensões centrais com ação trivial do núcleo,
\[
\boxed{\{\text{extensões centrais de }\Gamma_i\text{ por }C_2\}/\cong
\ \longleftrightarrow\ H^2(\Gamma_i;\mathbb F_2).}
\]
A bijeção é dada pela classe do cociclo fator da seção \(t^v s^\epsilon\); a associatividade da lei construída garante a identidade de 2-cociclo.

## 5. Checagem independente das dimensões

AH.7.473, a partir da cohomologia integral homologada em AH.7.470 e da sequência dos coeficientes universais, dá
\[
\dim_{\mathbb F_2}H^2(M_1;\mathbb F_2)=6,\qquad
\dim_{\mathbb F_2}H^2(M_2;\mathbb F_2)
=\dim_{\mathbb F_2}H^2(M_3;\mathbb F_2)=4.
\]
Logo os números esperados de classes são \(2^6=64\), \(2^4=16\), \(2^4=16\). Eles coincidem exatamente com as órbitas enumeradas em AH.532, AH.564 e explicadas estruturalmente em AH.565. A igualdade numérica é uma checagem independente; a bijeção decorre da construção e da equivalência de levantamentos demonstradas acima.

## Classificação e limites

- **Demonstrado:** o ansatz de onze parâmetros é completo para todas as extensões centrais de \(\Gamma_i\) por \(C_2\) com ação trivial no núcleo; as órbitas de gauge classificam \(H^2(\Gamma_i;\mathbb F_2)\).
- **Verificado computacionalmente:** enumeração integral de todas as tuplas válidas, partição em órbitas e concordância com as dimensões de \(H^2\) obtidas independentemente.
- **Não concluído:** classificação de extensões com outros núcleos, extensões não centrais, ou identificação com a torção de Whitehead em \(C_{15}\).

Esta conclusão substitui as ressalvas provisórias de AH.529–565 quanto à identificação das órbitas deste ansatz específico com \(H^2(\Gamma_i;\mathbb F_2)\). Não altera os limites relativos à torção de Whitehead: \(\operatorname{Wh}(C_{15})\) continua não resolvido.

## Homologação

**Homologada:** CI `53063565681` (job `164314111946`) concluída com `success` no commit `1d0eb630d4f570534fac2abd7dc7b0052f3a6be9`. O log confirmou 128, 64 e 64 apresentações válidas, quocientadas em 64, 16 e 16 órbitas; as dimensões independentes de (H^2) foram 6, 4 e 4. A prova estrutural da bijeção é dada nas seções 2–4; a CI confirma a enumeração finita e a concordância numérica.
