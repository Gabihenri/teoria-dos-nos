# AH.7.537-C15 — automorfismo integral e extensão das relações dos geradores

**Data:** 31/12/2026  
**Escopo:** ação \(\varphi\) no grupo central de classe dois do ansatz C15.

## Objetivo

Verificar a condição integral de invertibilidade de \(H\) e explicitar por que a preservação das relações de comutador nos geradores permite estender a aplicação definida nos geradores a um automorfismo do grupo \(N_c\).

## Critério

O grupo \(N_c\) é gerado por \(t_1,\ldots,t_4,z\), com \(z\) central, \(z^2=1\) e relações \([t_i,t_j]=z^{c_{ij}}\). A aplicação considerada é
\[
\varphi(t_j)=z^{b_j}t^{He_j},\qquad \varphi(z)=z.
\]

A preservação dos seis comutadores definidores é condição suficiente para que a atribuição nos geradores respeite a apresentação de \(N_c\), logo defina um endomorfismo. Se, além disso, \(H\in GL_4(\mathbb Z)\), a aplicação induzida no quociente \(N_c/\langle z\rangle\cong\mathbb Z^4\) é sobrejetiva. Como \(z\) é fixado, o endomorfismo é sobrejetivo em \(N_c\); a forma normal \((v,k)\) permite então recuperar também a coordenada central, garantindo a injetividade.

## Verificações exatas

O verificador verificadores/ah7537_c15_integral_automorphism_global_extension.py:

- calcula \(\det H\) por expansão inteira;
- verifica \(H^2=I\), logo \(H^{-1}=H\);
- verifica \(Ha=a\);
- verifica a preservação dos seis comutadores para os 2048 vetores de parâmetros \((c,b,q)\) em cada modelo;
- usa a geração por \(t_1,\ldots,t_4,z\) para justificar a extensão das identidades dos geradores a todos os elementos.

Os três modelos têm determinante \(\pm1\); o verificador registra o sinal exato no CI. A condição de automorfismo é independente de \(q\), que só entra na relação do quadrado de \(s\).

## Classificação e limites

- **Demonstrado por cálculo inteiro:** unimodularidade de \(H\), identidade \(H^2=I\), invariância de \(a\) e preservação dos comutadores para todos os parâmetros binários enumerados.
- **Demonstrado estruturalmente:** a preservação das relações dos geradores estende a atribuição a um endomorfismo de \(N_c\); a unimodularidade e a fixação de \(z\) dão o automorfismo.
- **Ainda não demonstrado nesta etapa:** compatibilidade completa da relação \(s^2=z^qt^a\) com a apresentação de extensão para todo representante, equivalência por cobordos, completude do ansatz em \(H^2\), ou determinação da classe de Whitehead em C15.

O resultado não homologa AH.535 retroativamente. A identidade global do fator de seção ainda depende de concluir a construção da extensão e suas relações de normalização.

## Próximo passo

AH.538 deve isolar e verificar a condição \(\varphi^2=\operatorname{Inn}(t^a)\) em forma algébrica, separando a parte linear em \(\mathbb Z^4\) da correção central em \(\mathbb F_2\), e verificar \(\varphi(t^a)=t^a\).
