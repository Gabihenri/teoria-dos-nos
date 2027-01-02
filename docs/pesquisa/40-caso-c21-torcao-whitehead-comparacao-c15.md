# 40. Caso C21: torção de Whitehead e comparação com C15

**Estado editorial:** síntese de trabalho baseada no documento técnico do Capítulo 32 e nos registros AH.7.450-C21 e AH.7.432. O capítulo compara dois cálculos específicos; não afirma uma classificação geral para grupos cíclicos compostos.

## 40.1. Objetivo e convenções

O caso \(C_{21}\) fornece um segundo exemplo de comparação entre órbitas aritméticas de multiplicadores e torção de Whitehead. A construção de cadeias segue as convenções Davis–Kirk fixadas nos registros AH.7.405 e AH.7.410. É essencial distinguir: (i) a unidade residual no anel de grupo; (ii) sua classe em \(\operatorname{Wh}(C_{21})\); (iii) a torção do representante celular construído. A passagem entre esses objetos depende das convenções e da construção de cadeia documentadas.

## 40.2. Multiplicadores admissíveis

Para autoaplicações de grau \(+1\) de \(L(21,1)\), os multiplicadores satisfazem
\[
a^2\equiv1\pmod{21}.
\]
As soluções são \(1,8,13,20\), com órbitas pela inversão \(\{1,20\}\) e \(\{8,13\}\). Isso é uma classificação aritmética dos multiplicadores admissíveis, não uma classificação de todos os homeomorfismos ou autoequivalências.

## 40.3. Unidade residual para \(a=8\)

No anel \(R=\mathbb Z[t]/(t^{21}-1)\), ponha
\[
N=1+t+\cdots+t^{20},\qquad
F_1=F_2=1+t+\cdots+t^7.
\]
Como \((1-8^2)/21=-3\), a construção registrada fornece
\[
F_3=F_1^2-3N.
\]
As identidades de cadeia são
\[
(t-1)F_1=t^8-1,\qquad
(t-1)F_3=(t^8-1)F_2.
\]
A expansão integral é
\[
\begin{aligned}
F_3={}&-2-t+t^3+2t^4+3t^5+4t^6+5t^7+4t^8\\
&+3t^9+2t^{10}+t^{11}-t^{13}-2t^{14}\\
&-3t^{15}-3t^{16}-3t^{17}-3t^{18}-3t^{19}-3t^{20}.
\end{aligned}
\]
O verificador ah7450_c21_torsion_unit.py constrói a matriz circulante de multiplicação por \(F_3\), verifica determinante \(1\), augmentation \(F_3(1)=1\) e um inverso integral explícito \(G\), com
\[
F_3G\equiv1\pmod{t^{21}-1}.
\]
Assim, \(F_3\) é uma unidade de \(\mathbb Z[C_{21}]\), não apenas uma unidade após extensão ciclotômica.

## 40.4. Torção e ordem da classe

Com as convenções de cadeia citadas, o registro AH.7.450-C21 identifica a torção do representante \(a=8\) com
\[
\tau_8=[F_3]^{-1}\in\operatorname{Wh}(C_{21}).
\]
A augmentation é 1 e \(F_3\) não é \(\pm t^j\), pois tem vários coeficientes não nulos. Pelo teorema de Higman para unidades de torção em anéis de grupo integrais de grupos abelianos finitos, uma unidade de ordem finita seria trivial. Portanto a classe \([F_3]\), e também sua inversa, tem ordem infinita em \(\operatorname{Wh}(C_{21})\). A simetria documentada \(a\mapsto-a\) dá \(\tau_{13}=\tau_8\); a identidade e seu par de inversão têm torção zero:
\[
\tau_1=\tau_{20}=0,\qquad
\tau_8=\tau_{13}=[F_3]^{-1}\ne0.
\]

## 40.5. Comparação limitada com C15

| Aspecto | \(C_{15}\) | \(C_{21}\) |
|---|---|---|
| Multiplicadores admissíveis | \(1,4,11,14\) | \(1,8,13,20\) |
| Órbitas pela inversão | \(\{1,14\},\{4,11\}\) | \(\{1,20\},\{8,13\}\) |
| Unidade residual não trivial | \(F_3^{(4)}\) | \(F_3\) |
| Ordem da classe residual | Infinita, AH.7.432 | Infinita, AH.7.450-C21 |
| Coordenadas em base integral de \(Wh\) | Registradas em AH.7.446-C15, sob as hipóteses ali expostas | Não calculadas |
| Identificação com a colagem geométrica original | **Em aberto** | Não é objeto resolvido por este cálculo |

A comparação mostra que, nos dois representantes celulares específicos e sob as convenções documentadas, a classe residual não trivial distingue a órbita não identidade da órbita identidade. Isso é uma observação sobre \(C_{15}\) e \(C_{21}\), não um teorema para todo \(C_n\) composto.

## 40.6. Classificação epistemológica

- **Demonstrado nos registros:** as soluções da congruência de multiplicadores; as identidades de cadeia; a construção da unidade integral \(F_3\); a identificação da torção \([F_3]^{-1}\) sob as convenções citadas; a infinitude da classe via Higman.
- **Verificado computacionalmente:** multiplicação cíclica exata \(F_3G=1\), determinante da matriz circulante igual a 1 e augmentation, pelo verificador ah7450_c21_torsion_unit.py. A descrição do registro original informa que não houve CI remota naquela etapa; não se atribui aprovação de CI inexistente.
- **Condicional ao quadro de convenções:** a interpretação como torção do representante celular depende da construção Davis–Kirk e das convenções AH.7.405/AH.7.410.
- **Em aberto:** base integral global e coordenadas de \(\tau_8\) em \(Wh(C_{21})\), classificação de todos os homeomorfismos de \(L(21,1)\), e qualquer generalização para outros \(n\).

## 40.7. Proveniência

Fonte técnica: [Capítulo 32 — Torção de Whitehead das autoequivalências de \(L(21,1)\)](32-torcao-whitehead-autoequivalencias-lens-c21.md). Registro principal: diário AH.7.450-C21. Verificador: ah7450_c21_torsion_unit.py. Para a comparação C15: AH.7.432, AH.7.446-C15 e [Capítulo 39](39-caso-c15-resultados-algebricos-lacuna-topologica.md). Referências clássicas e convenções devem ser conferidas no acervo bibliográfico antes de submissão.

**Ressalva C15:** este capítulo não identifica a colagem geométrica original C15 com os modelos algébricos auxiliares, não calcula a torção da colagem original e não declara resolvida a questão topológica C15.

**Estado:** síntese de trabalho; revisão bibliográfica, build e inspeção visual do PDF pendentes.
