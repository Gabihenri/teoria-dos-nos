# AH.7.730-C15 — não isomorfismo abstrato dos grupos M1 e M3

**Data:** 2027-01-01  
**Estado:** argumento estrutural registrado; CI dedicada a confirmar.

## Grupos e subgrupo de translações

Para cada modelo, considere o grupo cristalográfico
\[
\Gamma_i=\langle T_z\ (z\in\mathbb Z^4),g_i\mid
g_iT_zg_i^{-1}=T_{H_i z},\quad g_i^2=T_{a_i}\rangle,
\]
com \(g_i(x)=H_ix+a_i/2\). Os dados satisfazem
\(H_i^2=I\) e \(H_i a_i=a_i\), e o quociente pelo reticulado de
translações é o grupo de holonomia \(C_2\).

Pelo teorema estrutural de Bieberbach, o subgrupo de translações é
característico (equivalentemente, é o subgrupo de Fitting nesses grupos).
Logo, qualquer isomorfismo abstrato \(\varphi:\Gamma_1\to\Gamma_3\)
teria de restringir-se a um automorfismo do reticulado:
\[
\varphi(T_z)=T_{Pz},\qquad P\in GL(4,\mathbb Z).
\]
No quociente de holonomia, o gerador não trivial deve ir para a classe
não trivial. Assim, \(g_1\) é enviado a um elemento da forma
\(T_vg_3\) ou \(T_vg_3^{-1}\). Ambos induzem por conjugação a mesma
parte linear \(H_3\), pois \(H_3^{-1}=H_3\). Preservar a ação sobre as
translações força
\[
PH_1=H_3P.
\]

## Obstrução

AH.7.729 resolveu integralmente essa equação: todos os intertwiners têm
\[
\det P=2(ch-dg)(-as+br+cs-3dr),
\]
para parâmetros inteiros. Portanto \(\det P\) é par e nunca pode ser
\(\pm1\). Não existe o automorfismo integral necessário do reticulado.

## Conclusão

Sob a identificação de \(\Gamma_1,\Gamma_3\) como os grupos de
Bieberbach codificados pelos dados acima, eles **não são isomorfos como
grupos abstratos**. A obstrução é mais forte que a ausência de conjugação
afim: decorre da característica do subgrupo de translações e da ação de
holonomia.

## Limites

A conclusão compara apenas os grupos dos modelos M1 e M3. Não identifica
o espaço de colagem original C15 com qualquer um deles, não determina
\(Wh(C_{15})\), e não deve ser transferida a outros grupos sem verificar
as hipóteses de Bieberbach e a identificação do subgrupo de translações.
A CI computacional verifica as identidades e a parametrização em amostras
finitas; o argumento universal depende do teorema estrutural e da
fatoração algébrica exata de AH.729, não da enumeração.
