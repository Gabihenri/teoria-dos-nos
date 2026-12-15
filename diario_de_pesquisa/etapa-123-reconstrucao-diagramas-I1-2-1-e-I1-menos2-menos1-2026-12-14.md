# Etapa 123 — Reconstrução dos modelos diagramáticos I₁(2;1) e I₁(−2;−1) — 14/12/2026

## 1. Objetivo e fontes

Reconstruir, em notação de caixas de torção, os dois modelos de inversão forte do figure-eight obtidos na Etapa 122.

Fonte primária: M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), pp. 176–196, Kinokuniya, 1986; Figura 2.5(a), p. 184, e Proposição 3.6, pp. 187–188.

PDF do autor: https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf

A Figura 2.5(a) define o modelo geral I₁(α₁,…,αₙ;c₁,…,cₙ). A legenda especifica que uma caixa rotulada por b representa b *right-hand half twists*. Portanto, o sinal do inteiro fixa a mão da meia-torção segundo a convenção da figura.

## 2. Especialização da fração contínua

Para o nó 2-bridge K(5,2), Sakuma usa
\[
\frac{5}{2}=[2,2].
\]
Como 2² ≢ 1 (mod 5), a Proposição 3.6(1) fornece:
\[
I_1(a_1;a_2/2)=I_1(2;1),
\qquad
I_1(-a_2;-a_1/2)=I_1(-2;-1).
\]

Na notação da Figura 2.5(a), há, para n=1, quatro caixas laterais rotuladas −c₁, uma caixa superior central α₁ e uma caixa inferior central α₁. A especialização é, assim:

| Modelo | Quatro caixas laterais | Caixa central superior | Caixa central inferior |
|---|---:|---:|---:|
| I₁(2;1) | −1 em cada caixa | +2 | +2 |
| I₁(−2;−1) | +1 em cada caixa | −2 | −2 |

A disposição e a conexão das fitas são exatamente as da Figura 2.5(a); a tabela substitui apenas os parâmetros. Em forma esquemática, a sequência de caixas no contorno superior é:

\[
[-c_1]\;—\;[-c_1]\;—\;[\alpha_1]\;—\;[-c_1]\;—\;[-c_1],
\]
com a caixa inferior [α₁] ligada pelas mesmas fitas curvas da figura original.

## 3. Leitura das duas configurações

**Modelo A — I₁(2;1).** As quatro caixas laterais contêm uma meia-torção esquerda (rótulo −1); as duas caixas centrais contêm duas meias-torções direitas (rótulo +2).

**Modelo B — I₁(−2;−1).** As quatro caixas laterais contêm uma meia-torção direita (rótulo +1); as duas caixas centrais contêm duas meias-torções esquerdas (rótulo −2).

Logo, a segunda configuração é obtida da primeira pela troca simultânea dos sinais de todos os parâmetros da caixa. Isso é a especialização algébrica do segundo modelo de Sakuma; não se deve, sem uma isotopia ou convenção adicional demonstrada, substituir essa observação por uma afirmação de que os desenhos planos são idênticos ou que a operação é apenas uma troca local de fios.

## 4. O que a reconstrução fixa — e o que não fixa

Fica determinado pela fonte:
- o modelo geral de caixas e a convenção de meia-torção;
- a especialização dos parâmetros para os dois modelos do nó 4₁;
- a existência de duas classes inequivalentes de inversões fortes, conforme a Proposição 3.6 e a discussão que a precede.

Ainda não fica determinado por esta figura:
- uma correspondência entre I₁(2;1) e o rótulo 4₁¹ ou 4₁² de KWZ21b;
- qual dos eixos nomeados na Figura 3.2 corresponde a cada desenho específico do 4₁ — a Figura 3.2(1) usa outro exemplo ilustrativo;
- a ordem pontual dos quatro extremos do tangle quociente em relação à palavra kht++;
- o extremo distinguido (*), que é dado adicional na construção dos invariantes de KWZ.

A figura 2.5(a) é um diagrama de construção por caixas de torção, não uma figura já identificada com o diagrama graduado de KWZ21b. A comparação de graduações será feita em etapa separada, com as convenções de orientação e framing explicitadas.

## 5. Verificação cruzada com a Etapa 122

A Etapa 122 registra os dois polinômios η publicados por Sakuma para as duas construções, na ordem da Proposição 3.6:
\[
\eta_1(t)=[2,-1,-1,1],
\qquad
\eta_2(t)=[-2,1,1,-1].
\]
Eles são opostos e não nulos, coerentemente com a Proposição 3.4(2), que relaciona as duas inversões de um nó hiperbólico amphicheiral de período 2 por reversão da orientação de S³.

Esses dados distinguem as classes de inversão forte, mas ainda não identificam, por si sós, o índice sobrescrito usado por KWZ21b. Não se fará essa identificação por suposição.

## 6. Próxima etapa

Confrontar os dados absolutos de graduação de 4₁¹ e 4₁² em KWZ21b com os dois modelos acima. O teste deverá:
1. transcrever exatamente as graduações e as convenções da fonte;
2. verificar quais dados mudam sob a troca de sinais/espelhamento do modelo;
3. separar a identificação da inversão forte da escolha do extremo distinguido;
4. declarar “não determinado” se os dados publicados não fornecerem uma correspondência inequívoca.

## 7. Classificação

- **Fato publicado:** os dois modelos decorrem da Proposição 3.6(1) de Sakuma.
- **Reconstrução direta da figura:** os parâmetros das caixas para n=1 são os indicados na tabela da Seção 2.
- **Fato publicado:** os η-polinômios das duas construções são opostos e não nulos.
- **Não determinado:** a correspondência com 4₁¹/4₁², com a palavra kht++ e com o puncture especial.
- **Sem alegação de originalidade ou prioridade.** O estudo permanece em andamento; a bibliografia continua preliminar.

## 8. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986; Figura 2.5(a), Proposições 2.3, 3.4 e 3.6.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, DOI: 10.2140/obs.2022.5.223; Tabela 1 e §4.
