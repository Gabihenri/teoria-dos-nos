# Etapa 199 — Completamento associativo filtrado em peso cinco — 14/12/2026

## 1. Objetivo

As Etapas 196–198 examinaram uma família de relações de Lie candidatas e seis levantamentos explícitos de syzygies. Nesta etapa ampliamos o teste: em vez de selecionar apenas comutadores específicos, calculamos todas as consequências bilaterais dos três relatores que podem contribuir até o peso cinco.

O cálculo é feito na álgebra associativa não comutativa completa até grau cinco. Isso equivale a um completamento linear filtrado do ideal de Magnus nessa faixa; não é ainda uma base de Gröbner não comutativa válida em todos os graus.

## 2. Ideal associativo de Magnus

Seja \(T=\mathbb Q\langle X_1,X_2,X_3\rangle\), graduada pelo comprimento das palavras. Para cada relator exato \(R_i\), usamos:
\[
f_i=E(R_i)-1,
\qquad E(m_j)=1+X_j.
\]
Os \(f_i\) começam no grau três e foram expandidos até grau cinco, conforme a Etapa 194.

No truncamento \(T_{\leq5}\), todo elemento do ideal bilateral gerado pelos \(f_i\) é combinação linear de:
\[
u f_i v,\qquad |u|+|v|\leq2,
\]
onde \(u,v\) são palavras nos três geradores. Há exatamente:
\[
3\left(1+6+27\right)=102
\]
produtos desse tipo. A contagem inclui todas as decomposições possíveis do grau adicional entre o multiplicador à esquerda e o multiplicador à direita.

A justificativa do limite é simples: cada \(f_i\) tem ordem pelo menos três; se \(|u|+|v|\geq3\), então \(u f_i v\) não contribui até o grau cinco.

## 3. Cancelamento dos graus inferiores

Ordenamos as 121 palavras de comprimentos zero a quatro e formamos a matriz cujas 102 colunas são as partes de graus zero a quatro dos produtos \(u f_i v\).

A eliminação exata sobre \(\mathbb Q\) fornece:
- posto da matriz de restrições inferiores: \(14\);
- dimensão do espaço de combinações que cancelam todos os graus zero a quatro: \(102-14=88\).

Aplicando essas 88 combinações à parte de grau cinco, obtemos o espaço de relações iniciais associativas de grau cinco:
\[
\boxed{\dim_{\mathbb Q} I^{\mathrm{in}}_5=54.}
\]
Aqui \(I^{\mathrm{in}}_5\) designa apenas a componente de grau cinco do ideal inicial bilateral de Magnus calculado a partir dos relatores exatos, no truncamento indicado.

## 4. Interseção com a álgebra de Lie livre

A componente de grau cinco da álgebra de Lie livre sobre três geradores tem dimensão:
\[
\dim L_5(3)=\frac{3^5-3}{5}=48.
\]
Usamos a base de Lyndon de 48 elementos e seus colchetes padrão.

A matriz concatenada do espaço associativo inicial e da álgebra de Lie tem posto \(84\). Portanto:
\[
\dim\bigl(I^{\mathrm{in}}_5\cap L_5(3)\bigr)
=54+48-84
=\boxed{18}.
\]

Esse passo é essencial: o posto 54 é associativo, não o número de relações de Lie. A interseção com os elementos de Lie tem dimensão 18.

## 5. Comparação com o módulo candidato das Etapas 196–197

Recalculamos os 24 geradores candidatos:
- seis elementos \([L_2,r_i]\);
- dezoito elementos \([X_k,[X_j,r_i]]\).

A matriz desses 24 elementos tem posto 18. Além disso, a concatenação dessa matriz com a matriz do espaço associativo inicial continua com posto 54. Logo, todos os 24 geradores candidatos pertencem ao espaço associativo inicial.

Como o módulo candidato tem dimensão 18 e a interseção de Lie calculada também tem dimensão 18, concluímos:
\[
\boxed{
I^{\mathrm{in}}_5\cap L_5(3)
=
\langle [L_2,r_i],\ [X_k,[X_j,r_i]]\rangle_{\mathbb Q}.
}
\]

Assim, no cálculo bilateral de Magnus até peso cinco, não aparece uma direção racional adicional de relações de Lie além do módulo candidato das Etapas 196–197.

A Etapa 196 já encontrou um menor \(18\times18\) de determinante \(1\) na matriz do módulo candidato em coordenadas de Lyndon. Isso prova que a rede candidata é primitiva no reticulado inteiro \(L_5(3)\). Portanto, a igualdade dos espaços racionais não esconde um índice finito para essa rede de relações de Lie.

## 6. O que foi efetivamente completado

Resultado fechado nesta faixa:
1. todos os multiplicadores bilaterais que podem contribuir até grau cinco foram incluídos;
2. todas as combinações que cancelam os graus inferiores foram calculadas;
3. o espaço associativo inicial tem dimensão 54;
4. sua interseção com \(L_5(3)\) tem dimensão 18;
5. essa interseção coincide com o módulo candidato anterior.

Isso é mais abrangente do que testar somente as seis syzygies de Jacobi. É um certificado linear exato para a componente de peso cinco do ideal bilateral de Magnus dos relatores apresentados.

## 7. Limites e interpretação para o grupo

Não chamamos esse procedimento de base de Gröbner completa: não foram tratados graus seis em diante, nem provada uma regra de redução global ou confluência em todos os pesos.

Também não identificamos, sem explicitar o teorema de comparação apropriado, o quociente associativo calculado com todo o quociente integral \(G_5/G_6\). A conclusão imediata é sobre o ideal inicial bilateral de Magnus e sua interseção racional com a álgebra de Lie livre.

O resultado fornece forte evidência estrutural e um certificado finito para a relação de peso cinco, mas não autoriza afirmar uma decomposição integral de \(G_5/G_6\), nem excluir torção por argumentos que não estejam cobertos pela identificação filtrada.

## 8. Verificação computacional

O script \`scripts/borromean_g5_grobner_completion.py\`:
- reconstrói os três relatores exatos;
- calcula \(E(R_i)-1\) até grau cinco com coeficientes inteiros;
- enumera os 102 multiplicadores bilaterais;
- calcula núcleo e postos por eliminação racional exata com \`fractions.Fraction\`;
- constrói a base de Lyndon de grau cinco;
- calcula a interseção associativa–Lie;
- verifica a inclusão e igualdade dimensional do módulo candidato.

Saída reproduzida:
\`\`\`text
Monomial two-sided multipliers: 102
Low-degree rows (weights 0..4): 121
Rank of low-degree constraint matrix: 14
Dimension of cancellation kernel: 88
Degree-five associative initial ideal rank: 54
Degree-five free Lie dimension: 48
Rank of sum (associative initial space + free Lie): 84
Intersection dimension: 18
Candidate Lie module rank: 18
Candidate contained in computed intersection: verified
Candidate equals the computed rational Lie intersection: verified
\`\`\`

O script usa somente a biblioteca padrão do Python. Todos os cálculos de posto são exatos, sem ponto flutuante.

## 9. Conclusão

A componente de peso cinco do ideal inicial bilateral de Magnus foi completada. Sua parte de Lie é exatamente o módulo candidato já obtido, de dimensão 18. Nenhuma relação racional adicional de Lie em peso cinco apareceu quando incluímos todos os multiplicadores bilaterais possíveis.

A pergunta seguinte deixa de ser “há outra relação de peso cinco?” e passa a ser “qual teorema de comparação permite transportar este certificado para o graduado inferior do grupo, e como controlar a estrutura integral?”. A Etapa 200 fará essa auditoria teórica antes de qualquer afirmação sobre \(G_5/G_6\).

## 10. Próxima etapa

Etapa 200 — auditar a passagem entre o ideal inicial de Magnus, a álgebra de Lie de Malcev e o graduado da série central inferior do grupo. Distinguir a conclusão racional da integral e investigar se a primitividade da rede de relações é suficiente para excluir torção em peso cinco.
