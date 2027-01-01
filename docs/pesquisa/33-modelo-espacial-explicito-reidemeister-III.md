# 33. Modelo espacial explícito para o movimento de Reidemeister III

**Estado:** lema local demonstrado por uma isotopia ambiente explícita em \(\mathbb R^3\); verificador racional aprovado em CI. A identificação ponto a ponto com as poligonais ilustrativas do SVG TN-V-008 não é afirmada.

## 33.1. Três fios espaciais

Considere os três fios parametrizados por \(x\in\mathbb R\), com parâmetro temporal \(t\in[-1,1]\):

\[
 A(x)=(x,0,1),\qquad
 B(x)=(x,x,0),\qquad
 C_t(x)=(x,-x+t,-1).
\]

As alturas são distintas e constantes: \(z_A=1\), \(z_B=0\) e \(z_C=-1\). Portanto, os três fios são disjuntos em \(\mathbb R^3\) para todo \(t\). Cada fio é uma imersão própria e regular; como a primeira coordenada é \(x\), cada parametrização é injetiva.

## 33.2. Isotopia ambiente explícita

Defina
\[
 f(z)=\frac{z(z-1)}2,\qquad
 F_t(x,y,z)=\bigl(x,\ y+t f(z),\ z\bigr).
\]

Temos \(f(1)=0\), \(f(0)=0\) e \(f(-1)=1\). Logo:
- \(F_t(A(x))=A(x)\);
- \(F_t(B(x))=B(x)\);
- \(F_t(C_0(x))=C_t(x)\).

Além disso, para cada \(t\), a aplicação é um difeomorfismo global, com inversa explícita
\[
 F_t^{-1}(x,y,z)=\bigl(x,\ y-t f(z),\ z\bigr).
\]
A dependência em \(t\) é suave e \(F_0=\mathrm{id}\). Assim \((F_t)_{t\in[-1,1]}\) é uma isotopia ambiente explícita de \(\mathbb R^3\), não apenas uma família de configurações sem colisão.

## 33.3. Projeções e cruzamentos

Na projeção \(\pi(x,y,z)=(x,y)\), os traços são
\[
 a(x)=0,\qquad b(x)=x,\qquad c_t(x)=-x+t.
\]
As abscissas dos cruzamentos são obtidas exatamente:
\[
 x_{AB}=0,\qquad x_{AC}=t,\qquad x_{BC}=t/2.
\]

Para \(t<0\), a ordem ao longo da coordenada \(x\) é
\[
 AC < BC < AB.
\]
Para \(t>0\), a ordem é
\[
 AB < BC < AC.
\]
Portanto, a ordem se inverte ao atravessar \(t=0\), como no movimento III.

Em \(t=0\), os três traços projetados passam por \((0,0)\). No espaço, porém, os pontos são
\[
 (0,0,1),\quad(0,0,0),\quad(0,0,-1),
\]
que são distintos. O ponto triplo é uma singularidade da projeção, não uma colisão dos fios espaciais.

## 33.4. Relação com o diagrama TN-V-008

O modelo fornece uma realização espacial normal-form do evento de Reidemeister III e uma isotopia ambiente que o executa. A ordem de alturas \(A>B>C\) corresponde à convenção de sobrepassagem usada na figura. Contudo, o SVG atual é uma ilustração poligonal com coordenadas próprias; não foi demonstrado que seus seis caminhos sejam exatamente as projeções dos fios parametrizados acima sob uma única mudança de coordenadas. A equivalência entre a figura e este modelo normal-form deve ser documentada por uma construção de interpolação/correspondência antes de se declarar que o verificador do SVG certifica a isotopia espacial desenhada.

## 33.5. Limites e próximos passos

1. O lema prova uma isotopia ambiente explícita para o modelo de três fios não compactos em \(\mathbb R^3\).
2. Para a formulação relativa a um disco local com fronteira fixa, é necessário introduzir uma versão com suporte compacto e controlar os colares de fronteira.
3. A correspondência entre o modelo normal-form e os caminhos poligonais do SVG permanece uma tarefa separada.
4. Este resultado trata somente Reidemeister III. Não prova os movimentos I e II nem resolve a colagem C15 ou \(Wh(C15)\).

## 33.7. Verificação reproduzível

O script `verificadores/reidemeister_III_spatial_isotopy.py` usa aritmética racional exata para conferir as abscissas dos três cruzamentos, a inversão da ordem, os três níveis de altura, as regiões planas das funções de corte e o fluxo exato nos fios centrais. A existência e a fixação da fronteira decorrem da construção do campo suave compacto-suportado. A identidade de isotopia e a inversa são apresentadas simbolicamente acima; o script verifica as consequências algébricas finitas necessárias à auditoria.

Workflow: `.github/workflows/reidemeister-iii-spatial-isotopy.yml` — CI normal-form **53179215034** e CI compactamente suportada **53180242000**, ambas com sucesso.
