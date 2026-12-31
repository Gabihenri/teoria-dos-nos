# Etapa 583-CZ.3-AH.7.526-C15 — saturação do termo Ext pela imagem de Bockstein

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7526_c15_cohomology_uct_bockstein_exact_sequence.py`  
**Workflow:** [AH.7.526-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056219229)

## 1. Objetivo

Reconciliar os postos certificados em AH.525 com a sequência exata universal dos coeficientes para cohomologia, identificando precisamente qual parcela de \(H^2(X;\mathbb F_2)\) é explicada pelas classes de Bockstein e qual parcela permanece por construir.

## 2. Sequência exata universal

Para cada espaço \(X\) considerado, a UCT cohomológica fornece a sequência exata curta
\[
0\longrightarrow \operatorname{Ext}(H_1(X;\mathbb Z),\mathbb F_2)
\longrightarrow H^2(X;\mathbb F_2)
\longrightarrow \operatorname{Hom}(H_2(X;\mathbb Z),\mathbb F_2)
\longrightarrow 0.
\]
Como os grupos integrais já calculados têm posto livre de \(H_2\) igual a 2 e torções indicadas nos dados UCT, as dimensões dos termos extremos são:
- M1: \(\dim\operatorname{Ext}=2\), \(\dim\operatorname{Hom}=2+2=4\);
- M2: \(\dim\operatorname{Ext}=1\), \(\dim\operatorname{Hom}=2+1=3\);
- M3: \(\dim\operatorname{Ext}=1\), \(\dim\operatorname{Hom}=2+1=3\).

A sequência é exata e sobre o corpo \(\mathbb F_2\), portanto as dimensões somam: 6, 4 e 4.

## 3. Comparação com Bockstein

AH.525 certificou postos 2, 1 e 1 para as classes de Bockstein avaliadas nos ciclos Tor. Esses postos coincidem com as dimensões de \(\operatorname{Ext}(H_1,\mathbb F_2)\). Pela identificação natural do Bockstein associado à sequência de coeficientes com a parcela Ext, a imagem de Bockstein satura esse termo em cada modelo.

Consequentemente, o quociente de \(H^2(X;\mathbb F_2)\) pela imagem de Bockstein tem dimensões:
\[
\dim=4\ (M1),\qquad 3\ (M2),\qquad 3\ (M3),
\]
e a UCT o identifica com \(\operatorname{Hom}(H_2(X;\mathbb Z),\mathbb F_2)\).

## 4. Classificação

**Demonstrado por UCT e dados integrais previamente certificados:** as dimensões dos termos Ext, Hom e de \(H^2(X;\mathbb F_2)\), bem como a dimensão do quociente restante.

**Verificado computacionalmente:** a igualdade entre os postos de Bockstein AH.525 e as dimensões do termo Ext, e a reconciliação das dimensões totais.

**Não construído nesta etapa:** uma base explícita de cociclos bar que represente as 4, 3 e 3 direções do termo Hom; nem a identificação de representantes concretos de cada funcional sobre \(H_2(X;\mathbb Z)\).

## 5. Interpretação e limite

A etapa resolve a contabilidade dimensional: a parcela Bockstein explica exatamente o termo Ext, e o restante não é uma deficiência misteriosa de Sq¹, mas a parcela Hom da UCT. O problema seguinte é construir cociclos que representem explicitamente os funcionais sobre a homologia integral.

Não se afirma que uma classe individual de Cartan–Leray já foi identificada com cada funcional; isso exige construir os representantes e acompanhar a filtragem. A classe de Whitehead em C15 permanece não determinada.

## 6. Dependências

AH.500 (dimensões UCT), AH.516 (ciclos Tor), AH.524 (cociclos globais de Bockstein), AH.525 (não trivialidade e independência).

## 7. Próximo passo

Construir cochains de grau dois que representem os funcionais de \(\operatorname{Hom}(H_2(X;\mathbb Z),\mathbb F_2)\), começando pelos geradores explícitos de \(H_2(X;\mathbb Z)\), e verificar cociclo, avaliação e independência diretamente no complexo bar.
