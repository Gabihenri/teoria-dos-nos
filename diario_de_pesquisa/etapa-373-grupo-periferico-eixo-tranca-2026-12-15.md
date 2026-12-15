# Etapa 373 — Grupo periférico do eixo no modelo de trança fechada — 15/12/2026

## Objetivo

A Etapa 372 encontrou um modelo candidato para o enlace Borromeano acrescido de seu eixo de trança. Nesta etapa calculamos uma apresentação explícita do grupo do complemento de quatro componentes e identificamos o sistema periférico do eixo nesse modelo.

## 1. Ação de Artin

Seja (F_3=\langle x_1,x_2,x_3\rangle). Usamos a convenção
[
\sigma_i:
\begin{cases}
x_i\mapsto x_i x_{i+1}x_i^{-1},\\
x_{i+1}\mapsto x_i,
\end{cases}
qquad
\sigma_i^{-1}:
\begin{cases}
x_i\mapsto x_{i+1},\\
x_{i+1}\mapsto x_{i+1}^{-1}x_i x_{i+1}.
\end{cases}
]
Defina (gamma) como a automorfismo de Artin associado a (sigma_1\sigma_2^{-1}), e
[
\beta=\gamma^3
]
como a monodromia da trança ((\sigma_1\sigma_2^{-1})^3).

O script calcula as imagens reduzidas de cada gerador por (gamma) e (eta), sem aproximação numérica.

## 2. Grupo do complemento do candidato

O complemento do eixo de trança é um toro sólido. Retirando também o fecho da trança, obtemos o mapeamento-toro da aplicação de monodromia (eta) no disco com três pontos removidos. Portanto,
[
\pi_1(S^3\setminus(A_{br}\cup L_1\cup L_2\cup L_3))
\cong F_3\rtimes_\beta\mathbb Z.
]
Uma apresentação é
[
H=\langle x_1,x_2,x_3,t
\mid t x_i t^{-1}=\beta(x_i), i=1,2,3\rangle.
]
Aqui (t) é o gerador do mapeamento-toro e representa o meridiano positivo do eixo de trança, com a convenção adotada.

## 3. Sistema periférico do eixo

A fronteira do disco com três pontos removidos tem palavra
[
\delta=x_1x_2x_3
]
para a orientação e a escolha de arcos especificadas.

O cálculo exato verifica
[
\gamma(\delta)=\delta,
\qquad
\beta(\delta)=\delta.
]
Assim, o sistema periférico do eixo candidato é
[
\boxed{\mu_{A_{br}}=t,\qquad
\lambda_{A_{br}}=x_1x_2x_3,}
]
até a convenção simultânea de orientação, conjugação e ponto-base. A classe homológica da longitude é ((1,1,1)), em concordância com as Etapas 338 e 366.

## 4. Preenchimento e simetria de ordem três

Preencher o eixo no levantamento impõe (t=1), e produz
[
G_{br}=\langle x_1,x_2,x_3
\mid x_i^{-1}\beta(x_i)=1, i=1,2,3\rangle,
]
a apresentação padrão do grupo do fecho da trança.

Como (eta=\gamma^3), a ação induzida por (gamma) no grupo preenchido tem ordem que divide três. Sua ação na abelianização é o ciclo não trivial dos três meridianos; portanto tem ordem exatamente três.

O modelo orbifold candidato pode ser escrito
[
\langle x_1,x_2,x_3,s
\mid s x_i s^{-1}=\gamma(x_i), s^3=1\rangle.
]
Essa descrição é a realização algébrica natural da rotação de um terço do período da trança repetida três vezes.

## 5. Comparação com o eixo geométrico original

O eixo original possui a translação primitiva marcada
[
h=m_1m_2m_1^{-1}m_3m_1
]
e classe homológica ((1,1,1)). A longitude do eixo candidato também tem classe ((1,1,1)).

Isso é uma compatibilidade necessária, mas não suficiente. Não demonstramos:
- que (x_1x_2x_3) é conjugado a (h) no grupo Borromeano marcado;
- que a ação de Artin (gamma) coincide com a ação original (sigma) como automorfismo marcado (ou na classe externa apropriada);
- que existe isotopia ambiente equivariante entre os pares de quatro componentes.

A apresentação periférica completa do candidato agora está explícita; o problema seguinte é a comparação marcada com a construção hiperbólica original.

## Reprodutibilidade

- Script: `scripts/borromean_stage373_braid_axis_peripheral_group.py`
- Certificado: `certificados/borromean_stage373_braid_axis_peripheral_group.json`
- Workflow: `.github/workflows/borromean-stage373.yml`

**Classificação:** apresentação exata do grupo e do sistema periférico do eixo para o modelo candidato de trança fechada; a identificação com o eixo fixo original permanece em aberto.

## Verificação CI

A execução [49504720799](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49504720799) terminou com `success`. O script recalculou as automorfias de Artin \(\gamma\) e \(\beta=\gamma^3\), verificou a preservação da palavra de fronteira \(x_1x_2x_3\), a apresentação de preenchimento e a invariância da relação normal sob \(\gamma\). O certificado versionado foi reproduzido sem diferenças.
