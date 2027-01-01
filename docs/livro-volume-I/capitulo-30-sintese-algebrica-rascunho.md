# Capítulo 30 — Síntese editorial do núcleo algébrico (rascunho de trabalho)

**Estado:** texto de consolidação para revisão matemática; não substitui o arquivo técnico 30-colagem-integral-fronteira-c15.md e não está liberado para submissão.  
**Escopo:** síntese das seções 30.1–30.26, com distinção entre a fronteira externa em \(K_0\), a classe residual em \(\operatorname{Wh}(C_{15})\) e a lacuna topológica relativa à colagem original.

## 1. Problema e estrutura integral

Considere \(R=\mathbb Z[C_{15}]\cong\mathbb Z[t]/(t^{15}-1)\). O caso de ordem 15 não pode ser tratado apenas pela decomposição racional
\[
t^{15}-1=\Phi_1(t)\Phi_3(t)\Phi_5(t)\Phi_{15}(t).
\]
Embora os fatores sejam distintos e coprimos sobre \(\mathbb Q[t]\), eles não são coprimos dois a dois em \(\mathbb Z[t]\). A passagem para os quatro componentes ciclotômicos perde, portanto, a informação integral das congruências de colagem. O método correto usa quadrados de pullback e a sequência de Mayer–Vietoris em \(K\)-teoria.

Para um quadrado de Milnor \(P=A\times_C B\), a sequência relevante contém
\[
K_1(P)\longrightarrow K_1(A)\oplus K_1(B)
\xrightarrow{\Delta}K_1(C)\xrightarrow{\partial}K_0(P).
\]
O cálculo da imagem de \(\Delta\) controla a imagem da fronteira \(\partial\), mas não substitui a determinação de toda a estrutura de \(K_1(P)\) nem a identificação de uma aplicação celular específica.

## 2. Imagem externa e classe de fronteira

No quadrado externo documentado no capítulo, o anel finito de colagem é
\[
C_0\cong\mathbb F_3\times\mathbb F_{81}.
\]
Na componente \(\mathbb F_{81}\), escreve-se
\[
\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x)),\qquad y=1+x.
\]
As identidades exatas usadas no cálculo incluem
\[
\operatorname{ord}(y)=40,\qquad
\operatorname{ord}(1-x)=80,\qquad y^{32}=x.
\]
A auditoria das unidades compatíveis, incluindo a unidade \(\lambda=1-\zeta_{15}\), fecha a inclusão superior que faltava nas primeiras versões. O resultado corrigido é
\[
\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\operatorname{im}\Delta|=80.
\]
Como \(|K_1(C_0)|=160\), a imagem de \(\partial\) tem ordem 2. O elemento \(u=(1,1-x)\) representa o coset não trivial, e a construção de colagem de Milnor fornece
\[
P_u=\{(a,b)\in A\oplus B:\bar a=u\bar b\}.
\]
A classe \([P_u]-[R]\in K_0(R)\) é o elemento não nulo de ordem 2 na imagem dessa fronteira externa.

**Separação necessária:** esse elemento de \(K_0(R)\) não é a torção de Whitehead de uma equivalência celular. O resultado fecha um cálculo de fronteira no quadrado externo; não identifica, por si só, a colagem geométrica original C15.

## 3. Unidade residual e classe de Whitehead do representante algébrico

A unidade residual considerada no capítulo é
\[
F_3^{(4)}=t+2t^2+3t^3+2t^4+t^5-t^7-t^8-t^9-t^{10}-t^{11}-t^{12}-t^{13}-t^{14}.
\]
Ela tem augmentation 1. Como \(R\) é comutativo, o determinante fornece \(K_1(R)\to R^\times\). A unidade não é da forma \(\pm t^j\), pois tem vários coeficientes não nulos. O argumento registrado com o teorema de Higman exclui também que alguma potência seja trivial modulo unidades triviais: uma unidade de ordem finita em \(\mathbb Z[C_{15}]\), para \(C_{15}\) finito abeliano, seria trivial. Assim, para o representante algébrico estudado, a classe residual em \(\operatorname{Wh}(C_{15})\) é não trivial e de ordem infinita.

Há ainda uma normalização integral:
\[
F_3^{(4)}=t^3(\eta_4-N),\qquad N=1+t+\cdots+t^{14}.
\]
Como \(t^3\) é uma unidade trivial, a classe coincide com a classe de \(\eta_4-N\) em \(\operatorname{Wh}(C_{15})\).

O grupo \(\operatorname{Wh}(C_{15})\) tem posto 4. O cálculo de logaritmos localiza a contribuição não torsional do representante no componente de condutor 15, e a unidade real \(\eta_4\) tem coordenada \((0,2,0)\) na base integral \((\xi_2,\xi_4,u_5)\) das unidades reais do campo real ciclotômico. **Essa coordenada no grupo de unidades reais não é automaticamente a coordenada da classe no grupo de Whitehead**, porque os levantamentos precisam respeitar as congruências integrais entre componentes ciclotômicos.

## 4. Levantamentos integrais e limites do cálculo

A matriz de avaliação integral para os quatro fatores ciclotômicos tem determinante
\[
30375=3^5\,5^3
\]
e forma normal de Smith com fatores invariantes
\[
1^{\times10},\;3,\;3,\;15,\;15,\;15.
\]
Isso mostra que a avaliação é racionalmente invertível, mas não uma mudança de base unimodular sobre \(\mathbb Z\).

Os levantamentos puros das direções \(\eta_2\) e \(u_5\) não existem, mesmo após os ajustes por raízes da unidade examinados. Entretanto, combinações mistas admitem levantamentos unitários explícitos. Na base real integral corrigida \((\xi_2,\xi_4,u_5)\), a AH.7.445-C15 certifica o reticulado
\[
L_{\rm real}=\langle(2,0,-2),(0,1,4),(0,0,8)\rangle,
\qquad [\mathbb Z^3:L_{\rm real}]=16.
\]
Esse reticulado descreve a família de levantamentos estudada com os ajustes compatíveis especificados na etapa. Não deve ser identificado, sem argumento adicional, com a imagem completa de \(K_1(R)\) ou com uma base de \(\operatorname{Wh}(C_{15})\).

A base real \((\xi_2,\xi_4,u_5)\) é uma base de unidades do campo real ciclotômico, não uma base de Whitehead. A passagem entre esses objetos exige controlar o pullback integral e as unidades triviais.

## 5. O que os resultados não concluem

A narrativa deve manter separados quatro níveis:

1. **Resultado algébrico demonstrado:** cálculo da imagem externa \(\operatorname{im}\Delta\) e da imagem de ordem 2 da fronteira em \(K_0(R)\).
2. **Resultado sobre representante:** não trivialidade e ordem infinita da classe residual do representante \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\), conforme o argumento de determinante e Higman.
3. **Cálculo integral parcial:** levantamentos unitários e reticulados para famílias explicitamente especificadas; não equivalem automaticamente a uma classificação global de todos os levantamentos.
4. **Questão topológica aberta:** a identificação da colagem geométrica original C15 com os modelos algébricos e com o representante celular estudado não foi demonstrada. Por isso, não se atribui à colagem original uma torção calculada apenas em um modelo auxiliar.

A questão em aberto não é a existência abstrata do grupo \(\operatorname{Wh}(C_{15})\), nem apaga o resultado algébrico sobre \(F_3^{(4)}\). O que falta é a ponte geométrica/celular que identifica o mapa original com o modelo cuja classe foi calculada, com bases, convenções e equivalências documentadas.

## 6. Referências e auditoria

A versão editorial final deverá manter referências completas e verificadas para:
- quadrados de Milnor e sequências de Mayer–Vietoris em \(K\)-teoria;
- unidades circulares e índice de Sinnott;
- teorema de Higman sobre unidades de anéis de grupo;
- posto e estrutura dos grupos de Whitehead de grupos cíclicos finitos;
- construção celular e convenções da torção de Whitehead para espaços lens.

Os números de CI, logs e diários de etapas devem ficar em um apêndice de reprodutibilidade ou suplemento, não interrompendo a demonstração no texto principal.

**Decisão provisória:** este texto é um núcleo de leitura para revisão por matemático especialista. Não é prova de identificação topológica da colagem original C15, não resolve \(\mathrm{Wh}(C15)\) para essa colagem e não autoriza submissão editorial.
