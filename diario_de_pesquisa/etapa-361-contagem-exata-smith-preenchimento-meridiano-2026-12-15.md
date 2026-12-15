# Etapa 361 — Contagem exata por preenchimento meridiano e teoria de Smith — 15/12/2026

## Resultado principal

A Etapa 360 obteve \(1\leq r\leq3\) para o número \(r\) de componentes do locus geodésico singular. Nesta etapa, a contagem é fechada:

\[
\boxed{r=1.}
\]

A ideia é estender a simetria de ordem três do exterior Borromeano ao preenchimento meridiano \(S^3\). A teoria de Smith para ações de ordem prima em esferas de homologia força o conjunto fixo não vazio a ser uma esfera de homologia de dimensão um. Como o conjunto fixo já é uma união de círculos, ele só pode ter uma componente.

## 1. A simetria preserva os preenchimentos meridianos

Seja \(M=S^3\setminus\operatorname{int}\nu(L)\) o exterior compacto do enlace Borromeano, com três toros de fronteira \(T_1,T_2,T_3\). A simetria \(f\) de ordem três:

- é induzida pela isometria orientadora da Etapa 332;
- satisfaz \(f^3=\mathrm{id}\);
- permuta ciclicamente \(T_1,T_2,T_3\);
- envia a classe meridiana de cada componente à classe meridiana da componente seguinte.

Essas propriedades estão certificadas nas Etapas 331–332. O preenchimento de Dehn meridiano em cada \(T_i\) é exatamente o preenchimento que recupera \(S^3\).

Uma homeomorfia de toro que preserva a inclinação meridiana estende-se a uma homeomorfia entre os sólidos-toro de preenchimento correspondentes. Como os três toros são permutados ciclicamente, escolhemos extensões \(F_1:V_1\to V_2\) e \(F_2:V_2\to V_3\). Definimos a terceira por
\[
F_3=(F_2F_1)^{-1}:V_3\longrightarrow V_1.
\]
Na fronteira, essa definição coincide com a terceira restrição de \(f\), pois \(f^3=\mathrm{id}\). Portanto as extensões colam com \(f\) e satisfazem
\[
F^3=\mathrm{id}_{S^3}.
\]
A extensão pode ser escolhida suave e orientadora, pois \(f\) é orientadora e os mapas periféricos preservam as inclinações meridianas.

Como \(f\) já tem ordem exatamente três no exterior, \(F\) também tem ordem exatamente três em \(S^3\).

## 2. O conjunto fixo não toca o enlace preenchido

A simetria permuta os três componentes do enlace ciclicamente. Se um ponto \(p\) do enlace fosse fixo, ele pertenceria a um componente \(L_i\), mas \(F(p)\) pertenceria a \(L_{i+1}\). Como os componentes são disjuntos, isso é impossível.

Logo
\[
\operatorname{Fix}(F)\cap L=\varnothing.
\]
Consequentemente,
\[
\operatorname{Fix}(F)=\operatorname{Fix}(f|_M).
\]

Pela Etapa 334, esse conjunto é não vazio, compacto e unidimensional. Como a ação é suave, ele é uma subvariedade fechada de dimensão um: uma união disjunta de \(r\) círculos.

## 3. Aplicação da teoria de Smith

O espaço \(S^3\) é uma esfera de homologia sobre \(\mathbb F_3\). O grupo \(C_3\) age suavemente sobre \(S^3\). Pelo teorema de ponto fixo de Smith, o conjunto fixo não vazio de uma ação de um grupo finito de ordem prima sobre uma esfera de homologia módulo \(p\) é, ele próprio, uma esfera de homologia módulo \(p\).

Assim, \(\operatorname{Fix}(F)\) é uma esfera de homologia módulo 3. Como já sabemos que é uma variedade compacta de dimensão um, seus números de Betti devem ser os de \(S^1\):
\[
b_0(\operatorname{Fix}(F);\mathbb F_3)=1,
\qquad
b_1(\operatorname{Fix}(F);\mathbb F_3)=1.
\]

Mas uma união disjunta de \(r\) círculos tem
\[
b_0=r,\qquad b_1=r.
\]
Portanto \(r=1\).

Concluímos:
\[
\boxed{\text{O enlace geodésico singular no orbifold quociente tem exatamente uma componente.}}
\]

Referência padrão: G. E. Bredon, Introduction to Compact Transformation Groups, Academic Press, 1972, capítulo III, teoria de Smith. O resultado usado é a propriedade de que o conjunto fixo de uma ação de um grupo de ordem prima em uma esfera de homologia módulo \(p\), se não vazio, é uma esfera de homologia módulo \(p\).

## 4. Relação com as etapas anteriores

- Etapa 334: garante que o conjunto fixo é não vazio e consiste em geodésicas fechadas.
- Etapa 338: identifica uma translação primitiva explícita ao longo de um eixo fixo,
  \[
  h=g_{665}g_{68}^{-1}g_{668}^{-1}g_{665}.
  \]
- Etapa 359: prova \(H^1(C_3,K)\cong H^1(C_3,G)\), portanto a contagem cohomológica e a geométrica referem-se às mesmas classes.
- Etapa 360: obtém independentemente o limite \(1\leq r\leq3\).
- Etapa 361: usa o preenchimento meridiano a \(S^3\) e Smith para concluir \(r=1\).

## 5. O que foi determinado e o que continua aberto

**Determinado:** existe exatamente uma componente do locus geodésico singular no orbifold quociente.

**Ainda não determinado nesta etapa:**
- o tipo de nó da curva fixa dentro de \(S^3\);
- o comprimento geodésico e o comprimento complexo;
- coordenadas explícitas para o eixo;
- uma fórmula geométrica ponto a ponto para a isometria.

Não usamos a conjectura de Smith para concluir que a curva fixa é um nó trivial; usamos somente a conclusão homológica de conectividade do conjunto fixo.

## 6. Reprodutibilidade

- Script: scripts/borromean_stage361_smith_homology_sphere_exact_count.py
- Certificado: certificados/borromean_stage361_smith_homology_sphere_exact_count.json
- CI: .github/workflows/borromean-stage361.yml

**Classificação:** contagem exata provada, condicionada às realizações periféricas e à ação suave orientadora verificadas nas Etapas 331–334; a CI verifica a cadeia de hipóteses e preserva o certificado.

## Verificação CI

A CI dedicada concluiu com `success`: [execução 49499560576](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49499560576). O certificado foi gerado e confirmado em `certificados/borromean_stage361_smith_homology_sphere_exact_count.json`. A execução verifica as hipóteses periféricas e geométricas herdadas, a extensão de ordem três sobre os três preenchimentos e a aplicação da conclusão de Smith.
