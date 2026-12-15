# Etapa 364 — Cobertura não ramificada e dado periférico ausente — 15/12/2026

## Objetivo

A Etapa 363 determinou que, no quociente, o eixo singular e o nó regular são ambos não enodados e têm número de ligação absoluto três. O tipo completo do enlace de dois componentes permaneceu em aberto. Nesta etapa, recuperamos a sequência de grupos correta para o complemento do par e isolamos precisamente a informação que falta para avançar.

## 1. O recobrimento que contém o problema do enlace

Denote por \(A\) o eixo fixo no recobrimento \(S^3\), por \(L_1,L_2,L_3\) os três componentes Borromeanos, e por \(\bar A,\bar L\) suas imagens no quociente. Defina
\[
\widetilde X=S^3\setminus(A\cup L_1\cup L_2\cup L_3),\qquad
X=S^3\setminus(\bar A\cup\bar L).
\]

A ação de \(C_3\) é livre fora do eixo. Como o eixo e o nó são removidos, a restrição do mapa quociente é um recobrimento regular não ramificado:
\[
\widetilde X\longrightarrow X.
\]
Consequentemente,
\[
1\longrightarrow\pi_1(\widetilde X)
\longrightarrow\pi_1(X)
\longrightarrow C_3
\longrightarrow1.
\]

Essa é a extensão que controla o grupo do enlace quociente. Ela não deve ser confundida com o grupo orbifold já estudado.

## 2. Como o grupo orbifold se relaciona com essa extensão

Seja \(\mu_A\) um meridiano do eixo levantado, em \(\widetilde X\). Preencher o eixo em \(\widetilde X\) recupera o exterior Borromeano \(M=S^3\setminus(L_1\cup L_2\cup L_3)\). Pelo teorema de van Kampen,
\[
G=\pi_1(M)
\cong\pi_1(\widetilde X)/\langle\!\langle\mu_A\rangle\!\rangle.
\]

No quociente, um meridiano \(\bar\mu_A\) do eixo tem ordem três no grupo orbifold; seu levantamento após três voltas é o meridiano \(\mu_A\). Assim, o grupo orbifold
\[
\Gamma=G\rtimes_\sigma C_3
\]
é obtido do grupo do complemento \(X\) impondo a relação \(\bar\mu_A^3=1\). Em particular, a apresentação da Etapa 335 é uma apresentação orbifold, não a apresentação do grupo do enlace de dois componentes.

**Cuidado importante:** não é legítimo obter automaticamente \(\pi_1(X)\) simplesmente apagando a relação \(t^3=1\) da apresentação de \(\Gamma\). Os relatores \(A,B\) e as relações de conjugação são conhecidos depois de preencher o eixo levantado. Antes do preenchimento, esses relatores podem levantar a palavras não triviais envolvendo \(\mu_A\). É exatamente essa informação que a apresentação \(G\rtimes C_3\) esquece.

## 3. Módulo de homologia do recobrimento

O exterior de um enlace de quatro componentes em \(S^3\) tem
\[
H_1(\widetilde X;\mathbb Z)\cong\mathbb Z^4,
\]
com base meridiana \((\mu_1,\mu_2,\mu_3,\mu_A)\).

A simetria cíclica atua por
\[
\mu_1\mapsto\mu_2,\quad
\mu_2\mapsto\mu_3,\quad
\mu_3\mapsto\mu_1,\quad
\mu_A\mapsto\mu_A.
\]
Os coinvariantes identificam as três primeiras classes e preservam a classe do eixo:
\[
H_1(\widetilde X;\mathbb Z)_{C_3}
\cong
\mathbb Z\langle[\mu_1]\rangle\oplus
\mathbb Z\langle[\mu_A]\rangle
\cong\mathbb Z^2.
\]
Pela sequência de cinco termos, esses coinvariantes se injetam em H1(X;Z) como uma sub-rede de índice três, com cokernel Z/3; não são iguais a H1(X;Z). A Etapa 365 calcula a inclusão integral exata e corrige explicitamente a formulação informal desta etapa.

## 4. O que sabemos e o que falta

Já temos:
- o eixo e o nó quociente são não enodados;
- o número de ligação absoluto é três;
- a ação de \(C_3\) permuta os três meridianos Borromeanos;
- o gerador longitudinal primitivo do eixo levantado tem classe \((1,1,1)\) no exterior Borromeano;
- a sequência de grupos do recobrimento não ramificado foi identificada.

Falta:
1. construir \(\pi_1(\widetilde X)\), o grupo do exterior do enlace de quatro componentes que inclui o eixo;
2. identificar nele um meridiano baseado \(\mu_A\) do eixo;
3. determinar a ação de \(C_3\) nesse grupo antes de preencher o eixo;
4. recuperar o sistema periférico do par quociente.

O gerador \(h\) da Etapa 338 é uma longitude/translação ao longo do eixo, não o meridiano \(\mu_A\). Não devemos confundir os dois.

## 5. Conclusão e próxima etapa

A Etapa 364 não classifica o enlace quociente; ela corrige o objeto algébrico que precisa ser calculado. O grupo orbifold \(\Gamma\) é um quociente do grupo do enlace por uma potência do meridiano do eixo, e essa operação perde precisamente os dados necessários para distinguir o tipo completo do enlace.

O próximo passo é construir uma triangulação \(C_3\)-equivariante explícita do exterior truncado e extrair dela o grupo fundamental e a periferia do eixo. A existência abstrata de tal triangulação foi provada pela Etapa 333, mas ainda não foi construída em faceamentos concretos.

## Reprodutibilidade

- Script: scripts/borromean_stage364_unbranched_cover_peripheral_gap.py
- Certificado: certificados/borromean_stage364_unbranched_cover_peripheral_gap.json
- CI: .github/workflows/borromean-stage364.yml

**Classificação:** sequência exata de grupos e ação em \(H_1\) determinadas; lacuna periférica explicitada; classificação do enlace completo continua em aberto.

## Verificação CI

A CI dedicada concluiu com `success`: [execução 49500797620](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49500797620). O certificado `certificados/borromean_stage364_unbranched_cover_peripheral_gap.json` confirma a sequência exata do recobrimento não ramificado, a ação cíclica em (H_1(\widetilde X;\mathbb Z)\cong\mathbb Z^4) e os coinvariantes (\mathbb Z^2\). A verificação também registra explicitamente que o grupo do enlace quociente ainda não foi calculado.
