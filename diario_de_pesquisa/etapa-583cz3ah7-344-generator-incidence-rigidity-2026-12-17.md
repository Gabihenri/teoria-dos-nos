# Etapa 583-CZ.3-AH.7.344 — tradução da rigidez dos rótulos em incidências dos geradores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.335, AH.7.342 e AH.7.343.

## 1. Pergunta

O que a rigidez abstrata AH.7.343 exige da família concreta de geradores que realiza os sete rótulos?

## 2. Implicação estrutural condicional

Se a família dos rótulos admite o modelo de três coordenadas e três bloqueadores da AH.7.343, a realização dos sete subconjuntos não vazios força, a menos de permutação, bloqueadores unitários distintos. Na linguagem dos geradores, sejam (B_i) o gerador redundante e (C_1,C_2,C_3) os três geradores internos restantes. Para os três elementos (x_1,x_2,x_3) de (B_i), isso significa:
[
C_jcap B_i={x_j},qquad j=1,2,3,
]
após uma permutação. Em particular:
[
B_i=(C_1cap B_i),dotcup,(C_2cap B_i),dotcup,(C_3cap B_i).
]
As três interseções são singletons disjuntos. Esta é uma consequência do modelo de bloqueadores, não uma afirmação incondicional sobre toda família geométrica.

## 3. Auditoria concreta de AH.7.335

Na testemunha 10×10:
[
B_4={1,2,3},quad
B_1={1,4},quad B_2={2,5},quad B_3={3,6}.
]
Logo:
[
B_1cap B_4={1},quad
B_2cap B_4={2},quad
B_3cap B_4={3}.
]
A matriz de incidência (linhas = elementos de (B_4), colunas = (B_1,B_2,B_3)) é a identidade:
[
egin{pmatrix}
1&0&0\
0&1&0\
0&0&1
end{pmatrix}.
]

A fibra inferior exata ({7,15}) fornece uma segunda propriedade independente: cada um dos três geradores da base é indispensável. Seus testemunhos privados são:
[
B_1\setminus(B_2cup B_3)={4},quad
B_2\setminus(B_1cup B_3)={5},quad
B_3\setminus(B_1cup B_2)={6}.
]
Na testemunha, esses três testemunhos são distintos e estão fora de (B_4). A condição geral de indispensabilidade garante testemunhos privados, mas não garante, sem hipótese adicional, que estejam fora de (B_i); essa propriedade exterior é apenas observada nesta família.

## 4. Resultado

A testemunha AH.7.335 realiza simultaneamente:
- uma partição de (B_4) em três interseções unitárias com os geradores da base;
- uma matriz de incidência identidade;
- três testemunhos privados distintos para a fibra inferior exata de dois elementos;
- os sete rótulos não vazios de (B_4), conforme AH.7.343.

A tradução fornece um alvo concreto para uma obstrução futura: demonstrar que as restrições geométricas do problema impedem essa matriz de incidência identidade, ou impedem sua compatibilidade com as demais condições da fibra superior.

## 5. Verificação computacional

O verificador recalcula as interseções, a partição de (B_4), a matriz de incidência, os testemunhos privados e a fibra inferior por enumeração dos (2^{10}=1024) subconjuntos de geradores. Quatro testes cobrem esses certificados.

**Limite epistemológico:** o certificado confirma a estrutura da testemunha explícita. A implicação para famílias arbitrárias depende de a representação por três bloqueadores de AH.7.343 ser válida. Não se declara ainda uma obstrução geométrica nem uma classificação geral.

## 6. Arquivos

- `scripts/verify_stage583cz3ah7_344_generator_incidence_rigidity.py`
- `scripts/tests/test_stage583cz3ah7_344_generator_incidence_rigidity.py`
- `.github/workflows/verify-stage583cz3ah7-344.yml`

**Estado:** certificado local criado; homologação CI pendente.
