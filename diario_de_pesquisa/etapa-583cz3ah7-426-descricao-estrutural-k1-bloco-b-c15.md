# Etapa 583-CZ.3-AH.7.426 — descrição estrutural de K₁(B) pelo quadrado de Milnor

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo e controle de escopo

A etapa AH.7.425 mostrou que uma família finita de unidades ciclotômicas não amplia a imagem conhecida de \(K_1(B)\) no anel externo \(C_0\). Em vez de testar mais unidades isoladas, usamos a apresentação integral já obtida:
\[
B=\mathbb Z[t]/(\Phi_3\Phi_{15})
\cong \mathbb Z[\zeta_3]\times_D\mathbb Z[\zeta_{15}],
\qquad D\cong\mathbb F_{25}.
\]
O objetivo é descrever \(K_1(B)\) estruturalmente. Não tentamos ainda calcular explicitamente a imagem final em \(K_1(C_0)\).

## 2. Os dois anéis de inteiros

Como \(\Phi_3\) e \(\Phi_{15}\) são ciclotômicos,
\[
\mathcal O_3=\mathbb Z[\zeta_3],\qquad
\mathcal O_{15}=\mathbb Z[\zeta_{15}]
\]
são os anéis de inteiros dos corpos ciclotômicos correspondentes. O anel de colagem interno é
\[
D=\mathbb Z[t]/(\Phi_3,\Phi_{15})
\cong\mathbb Z[\zeta_3]/(5)
\cong\mathbb F_{25}.
\]
A sobrejetividade das duas reduções para D e a identificação do pullback são as da etapa AH.7.407.

## 3. K₁ dos componentes

Pelo teorema de Bass–Milnor–Serre, para o anel de inteiros de um corpo de números, o determinante induz
\[
K_1(\mathcal O_K)\cong\mathcal O_K^\times.
\]
Em particular, \(SK_1(\mathcal O_3)=SK_1(\mathcal O_{15})=0\).

Pelo teorema de Dirichlet:
- \(K=\mathbb Q(\zeta_3)\) tem \(r_1=0,r_2=1\), logo posto de unidades \(0\); suas unidades são as seis raízes da unidade \(\mu_6\).
- \(K=\mathbb Q(\zeta_{15})\) tem grau 8, \(r_1=0,r_2=4\), logo posto de unidades \(3\); suas unidades têm estrutura \(\mu_{30}\times\mathbb Z^3\).

Assim,
\[
K_1(\mathcal O_3)=\mu_6,\qquad
K_1(\mathcal O_{15})\cong\mu_{30}\times\mathbb Z^3.
\]
A estrutura abstrata desses grupos é determinada; não escolhemos ainda uma base explícita de unidades fundamentais de \(\mathcal O_{15}\).

## 4. O termo K₂ do anel finito

Para o corpo finito \(\mathbb F_{25}\), o cálculo de Quillen dá
\[
K_2(\mathbb F_{25})=0,\qquad
K_1(\mathbb F_{25})=\mathbb F_{25}^{\times}\cong C_{24}.
\]
Aplicando a sequência de Mayer–Vietoris ao quadrado de Milnor interno
\[
B=\mathcal O_3\times_{\mathbb F_{25}}\mathcal O_{15},
\]
o trecho relevante é
\[
K_2(\mathcal O_3)\oplus K_2(\mathcal O_{15})
\longrightarrow K_2(\mathbb F_{25})
\longrightarrow K_1(B)
\longrightarrow K_1(\mathcal O_3)\oplus K_1(\mathcal O_{15})
\longrightarrow K_1(\mathbb F_{25}).
\]
Como \(K_2(\mathbb F_{25})=0\), a aplicação \(K_1(B)\to K_1(\mathcal O_3)\oplus K_1(\mathcal O_{15})\) é injetiva. Pela exatidão, sua imagem é exatamente o núcleo da diferença das reduções. Portanto obtém-se a descrição exata
\[
\boxed{
K_1(B)\cong
\ker\!\left[
\mu_6\times(\mu_{30}\times\mathbb Z^3)
\longrightarrow\mathbb F_{25}^{\times}
\right].
}
\]
O mapa é a diferença entre as reduções das duas componentes. Esta descrição não pressupõe que unidades escolhidas anteriormente gerem \(\mathcal O_{15}^{\times}\).

## 5. Relação com a colagem externa C₀

O mapa \(B\to C_0=\mathbb F_3\times\mathbb F_{81}\) tem duas componentes que se identificam pelos fatores ciclotômicos:
- em \(\mathbb F_3\), \(t\mapsto1\), e a avaliação passa pela componente \(\mathcal O_3\);
- em \(\mathbb F_{81}\), \(t\mapsto x\), com \(\Phi_5(x)=0\), e a avaliação passa pela componente \(\mathcal O_{15}\).

Logo a imagem de \(K_1(B)\) em \(K_1(C_0)\) é a imagem, sob essas duas reduções, do núcleo de compatibilidade descrito na seção 4. Esta é uma caracterização estrutural exata da origem da imagem, mas não fornece ainda sua ordem: falta calcular as imagens das unidades de \(\mathcal O_{15}\) simultaneamente nos resíduos \(\mathbb F_{25}\) e \(\mathbb F_{81}\), respeitando a condição de compatibilidade com \(\mu_6\).

Não inferimos que a imagem seja todo \(K_1(C_0)\), nem que esteja contida no subgrupo de ordem 80 das etapas anteriores.

## 6. Classificação

**Demonstrado:** \(SK_1\) dos dois anéis de inteiros componentes é nulo; \(K_1(B)\) injeta no produto dos grupos de unidades e é exatamente o núcleo da diferença das reduções para \(\mathbb F_{25}^{\times}\).

**Determinado abstratamente:** \(K_1(\mathcal O_3)=\mu_6\) e \(K_1(\mathcal O_{15})\cong\mu_{30}\times\mathbb Z^3\).

**Ainda aberto:** base explícita de unidades fundamentais de \(\mathcal O_{15}\); imagem simultânea dessas unidades em \(\mathbb F_{25}^{\times}\) e \(\mathbb F_{81}^{\times}\); imagem completa de \(K_1(B)\to K_1(C_0)\); resolução da dicotomia da fronteira; classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

Não houve alteração ou execução de script, nem CI remota nesta etapa.

## 7. Próximo passo

Construir unidades fundamentais explícitas de \(\mathbb Q(\zeta_{15})\), preferencialmente a partir do subcampo real e de unidades ciclotômicas, e calcular suas duas reduções. A condição de colagem em \(\mathbb F_{25}^{\times}\) deve ser imposta antes de concluir quais classes realmente vêm de \(K_1(B)\).
