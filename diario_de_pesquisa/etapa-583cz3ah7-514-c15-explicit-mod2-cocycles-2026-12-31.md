# Etapa 583-CZ.3-AH.7.514-C15 — cociclos explícitos de grau um sobre \(\mathbb F_2\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7514_c15_explicit_mod2_cocycles.py\`

## 1. Lei do grupo e cociclos

Escrevemos \(\Gamma_i\) em forma normal \((v,\epsilon)=T(v)g^\epsilon\), com
\[
(v,\epsilon)(w,\delta)=
(v+H_i^\epsilon w+\epsilon\delta a_i,\epsilon+\delta\bmod2).
\]
Todo caráter \(\chi:\Gamma_i\to\mathbb F_2\) tem a forma
\[
\chi(v,\epsilon)=\mu(v)+\epsilon e,
\]
com \(\mu H_i=\mu\) e \(\mu(a_i)=0\). Os representantes abaixo foram escolhidos para completar as reduções integrais e formar bases de \(H^1(M_i;\mathbb F_2)\):

- M1: integrais \(X=(0,0,0,0;1)\), \(Y=(0,1,0,1;0)\); adicionais \(U=(1,0,0,0;0)\), \(V=(0,1,0,0;0)\).
- M2: integrais \(X=(1,0,0,0;0)\), \(Y=(0,0,0,0;1)\); adicional \(U=(0,0,0,1;0)\).
- M3: integrais \(X=(1,0,0,1;0)\), \(Y=(1,0,0,1;1)\); adicional \(U=(0,0,0,1;0)\).

Aqui o último componente indica o valor do caráter no gerador \(g\). Todos satisfazem as relações da apresentação; os conjuntos têm dimensões 4, 3 e 3.

## 2. Cociclos cup normalizados

Para cada par de caracteres \(\chi,\psi\), definimos
\[
c_{\chi,\psi}(g,h)=\chi(g)\psi(h)\in\mathbb F_2.
\]
Como \(\chi,\psi\) são homomorfismos, \(c\) é um 2-cociclo normalizado. A verificação algébrica usa
\[
\delta c(g,h,k)=
c(h,k)+c(gh,k)+c(g,hk)+c(g,h)=0
\]
em característica dois.

O verificador testa exatamente a lei de grupo, as relações dos caracteres e a identidade de cociclo numa família determinística de formas normais, para todos os pares de caracteres e triplas amostradas. A prova geral decorre da propriedade de homomorfismo.

## 3. Limite

Foram construídos cociclos explícitos para todos os produtos de geradores de \(H^1(F_2)\), mas ainda não foram avaliados em uma base de \(H_2(M_i;\mathbb F_2)\) nem reduzidos a coordenadas de \(H^2\). Portanto, esta etapa produz representantes, não a tabela de multiplicação completa.

**Demonstrado:** bases explícitas de caracteres de grau um e cociclos normalizados representando seus produtos cup.

Verificador: \`verificadores/ah7514_c15_explicit_mod2_cocycles.py\`.
