# Etapa 362 — O eixo singular é um nó trivial: aplicação da conjectura de Smith — 15/12/2026

## Resultado principal

A Etapa 361 provou que a simetria cíclica se estende a uma ação suave, orientadora e de ordem três em \(S^3\), com conjunto fixo não vazio e exatamente uma componente. Aplicamos agora a solução da conjectura de Smith:

\[
\boxed{\text{A curva fixa é um unknot em }S^3.}
\]

Além disso, a ação é conjugada a uma rotação padrão de \(S^3\). Portanto o espaço subjacente ao quociente \(S^3/C_3\) é novamente \(S^3\).

## 1. Hipóteses verificadas

Pelas Etapas 331–334 e 361:
- a simetria é induzida por uma isometria orientadora do complemento hiperbólico;
- ela tem ordem exatamente três;
- preserva as inclinações meridianas e permuta ciclicamente os três toros periféricos;
- estende-se suavemente sobre os três sólidos-toro de preenchimento;
- a extensão em \(S^3\) é orientadora, não trivial e tem conjunto fixo não vazio.

A Etapa 361 já mostrou que o conjunto fixo é uma única circunferência.

## 2. Conjectura de Smith

A conjectura de Smith, demonstrada para difeomorfismos de \(S^3\), afirma que o conjunto fixo de um difeomorfismo periódico, orientador e não trivial de \(S^3\), se não vazio, é um círculo não trivialmente entrelaçado? Não: é um círculo **não knotted**, isto é, um unknot. Mais precisamente, a ação é conjugada a uma rotação linear padrão.

Aplicando o teorema à extensão \(F:S^3\to S^3\):
\[
\operatorname{Fix}(F)\cong S^1
\]
e essa curva é o unknot em \(S^3\).

Referências:
- J. W. Morgan e H. Bass (eds.), The Smith Conjecture, Pure and Applied Mathematics 112, Academic Press, 1984.
- W. P. Thurston, The Geometry and Topology of 3-Manifolds, Theorem 3.4 (formulação da conclusão: uma difeomorfia periódica orientadora de \(S^3\), com pontos fixos, tem círculo fixo não enodado). Uma cópia do texto de Thurston é disponibilizada em https://www.ams.org/bull/1982-06-03/S0273-0979-1982-15003-0/S0273-0979-1982-15003-0.pdf.

## 3. Consequência para o quociente

A ação é conjugada à rotação padrão em torno de um círculo não enodado. O quociente do espaço ambiente é:
\[
S^3/C_3\cong S^3.
\]

Como os três componentes do enlace Borromeano são permutados transitivamente, sua imagem no quociente é um único nó \(\overline L\subset S^3\), disjunto do eixo de rotação. O eixo singular também desce a uma curva não enodada no espaço quociente.

Portanto a descrição topológica do orbifold fica mais precisa:
- espaço ambiente subjacente: \(S^3\);
- enlace regular projetado: um único nó \(\overline L\);
- locus singular: um único unknot, com isotropia \(C_3\);
- os dois estão disjuntos.

**Não determinamos nesta etapa o tipo de nó de \(\overline L\)** nem seu número de ligação com o eixo.

## 4. Limites e distinções

O teorema de Smith é usado aqui para o tipo de nó da curva fixa. A etapa anterior, baseada na parte homológica da teoria de Smith, já havia provado a unicidade da componente. São duas conclusões diferentes:
1. conectividade do conjunto fixo;
2. trivialidade do nó fixo em \(S^3\).

A segunda não decorre apenas da desigualdade de Betti; exige a solução da conjectura de Smith.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage362_smith_conjecture_unknotted_axis.py
- Certificado: certificados/borromean_stage362_smith_conjecture_unknotted_axis.json
- CI: .github/workflows/borromean-stage362.yml

**Classificação:** aplicação de um teorema clássico profundo, com hipóteses geométricas herdadas verificadas; o eixo singular é um unknot. O tipo de nó do componente Borromeano projetado permanece em aberto.
