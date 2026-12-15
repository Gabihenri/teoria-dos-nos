# Etapa 577 — auditoria de Fox em caracteres finitos e diagnóstico de vacuidade — 15/12/2026

## Objetivo

Investigar se especializações finitas da matriz de Fox podem fornecer uma obstrução necessária adicional para os mapas assinados cíclicos da família estudada nas Etapas 574–576.

A apresentação utilizada é a apresentação de Wirtinger com geradores m1,m2,m3 e relatores R1,R2,R3, conforme o certificado da Etapa 329.

## Critério necessário

Se uma palavra W pertence ao fecho normal dos relatores, sua derivada de Fox avaliada em qualquer caráter abeliano deve pertencer ao espaço gerado pelas linhas da matriz de Fox da apresentação avaliada nesse caráter.

O teste foi implementado sobre F_5, com a convenção:
- D_i(x_j)=delta_ij;
- D_i(x_j^-1)=-delta_ij*x_j^-1;
- D_i(uv)=D_i(u)+u D_i(v).

Foram selecionados deterministicamente quatro caracteres de posto 2:
(2,2,2), (2,2,3), (2,2,4), (2,3,2).

## Resultado da busca

A classe examinada é m_i -> w_i*m_(i+1)^epsilon_i*w_i^-1, com os três padrões de sinais da Etapa 412 e conjugadores w_i de comprimento até 2.

| Medida | Resultado |
|---|---:|
| Mapas examinados | 151.959 |
| Mapas rejeitados por alguma especialização | 0 |
| Mapas aprovados nas quatro especializações | 151.959 |
| Obstruções testemunhadas | 0 |

Cada padrão de sinais contribuiu com 50.653 mapas; os três padrões tiveram o mesmo resultado.

## Diagnóstico matemático: por que o teste é vacuoso

Os três relatores têm vetor de expoentes nulo. A substituição de cada gerador por um conjugado de um gerador assinado preserva a transformação da abelianização; portanto, cada palavra phi(R_i) também tem vetor de expoentes nulo.

A identidade fundamental de Fox dá, para qualquer palavra W e caráter rho:

sum_i D_i(W)(rho) * (rho(m_i)-1) = rho(W)-1.

Para W=phi(R_i), o lado direito é zero. Logo, a linha de derivadas especializada pertence ao núcleo da fronteira de augmentação com vetor (rho(m1)-1,rho(m2)-1,rho(m3)-1).

Nas quatro especializações selecionadas, a matriz de Fox da apresentação tem posto 2 e seu espaço de linhas coincide com esse núcleo, que também tem dimensão 2. Assim, o critério de pertencimento ao espaço de linhas é automaticamente satisfeito por qualquer imagem de relator com abelianização nula.

O verificador confirma:
- os vetores de expoentes dos relatores são nulos;
- os quatro espaços de linhas coincidem com os núcleos de augmentação;
- todas as imagens de relatores geradas nos 151.959 mapas também têm vetor de expoentes nulo.

Portanto, o resultado não é uma obstrução contra os candidatos. É um diagnóstico de que esta versão especializada do teste não pode distingui-los.

## Interpretação e limites

A busca é exata para os quatro caracteres e a classe finita examinada. A aprovação de todos os mapas não prova que eles descendam ao grupo apresentado, preservem o fecho normal, sejam automorfismos ou provenham de homeomorfismos.

A etapa evita uma conclusão indevida: o teste de Fox em caracteres finitos, quando reduzido apenas ao espaço de linhas, colapsa para a condição já imposta pela abelianização neste caso.

## Próxima etapa

Etapa 578: passar ao módulo de Alexander sobre o anel de Laurent completo, estudar a condição de pertencimento ao módulo de relações sem especializar os coeficientes em corpos finitos e identificar quais dados adicionais vão além da fronteira de augmentação. A regra de cadeia de Fox será usada para construir as matrizes induzidas pelos mapas candidatos.

## Homologação

- Verificador: `scripts/borromean_stage577_finite_character_fox_obstruction.py`.
- Certificado: `certificados/borromean_stage577_finite_character_fox_obstruction.json`.
- Workflow: `.github/workflows/borromean-stage577-finite-character-fox-obstruction.yml`.
- CI: run 49634674587, job verify, success.
