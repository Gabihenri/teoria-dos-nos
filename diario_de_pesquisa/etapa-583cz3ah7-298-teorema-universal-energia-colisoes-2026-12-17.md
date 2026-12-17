# Etapa 583-CZ.3-AH.7.298 — teorema universal da energia de colisões

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Resultado principal

A desigualdade investigada nas etapas AH.7.296 e AH.7.297 não é uma conjectura específica de famílias conectadas, cobridoras ou com \(C_4\). Ela decorre de uma propriedade elementar de toda aplicação de união.

Seja \(\mathcal B=(B_1,\ldots,B_m)\) uma família qualquer de conjuntos e
\[
\Phi(S)=\bigcup_{i\in S}B_i,\qquad S\subseteq[m].
\]
Para cada união \(Y\) na imagem, escreva
\[
n_Y=|\Phi^{-1}(Y)|.
\]
Definimos
\[
\mu=|\operatorname{Im}\Phi|,\quad
\Delta=2^m-\mu,\quad
E=\sum_Y\binom{n_Y}{2}.
\]

**Lema das fibras sem cardinalidade dois.** Toda fibra de \(\Phi\) tem cardinalidade 1 ou pelo menos 3.

**Prova.** Se \(S\ne T\) e \(\Phi(S)=\Phi(T)=Y\), então
\[
\Phi(S\cup T)=\Phi(S)\cup\Phi(T)=Y.
\]
Além disso, \(S\cup T\) é distinto de \(S\) e de \(T\): como \(S\ne T\), pelo menos um dos dois contém um índice ausente do outro. Portanto a fibra contém os três elementos distintos \(S,T,S\cup T\). \(\square\)

## 2. Identidade exata

Como as fibras particionam o domínio,
\[
\Delta=\sum_Y(n_Y-1),
\qquad
E=\sum_Y\binom{n_Y}{2}.
\]
Consequentemente,
\[
\begin{aligned}
2E-3\Delta
&=\sum_Y\left[n_Y(n_Y-1)-3(n_Y-1)\right]\\
&=\boxed{\sum_Y(n_Y-1)(n_Y-3)}.
\end{aligned}
\]

Pelo lema, \(n_Y\) é 1 ou \(n_Y\geq3\). Cada parcela é, portanto, não negativa. Concluímos o teorema:

\[
\boxed{2E\geq3(2^m-\mu).}
\]

A igualdade ocorre se, e somente se, todas as fibras não unitárias têm cardinalidade exatamente 3.

Não foram usadas hipóteses de conectividade, cobertura, não-vazio dos geradores, presença de \(C_4\), nem igualdade entre as dimensões dos dois lados da incidência. O resultado vale para qualquer família de conjuntos.

## 3. Consequência para AH.7.296 e AH.7.297

A conjectura auxiliar testada por enumeração em 5×5 e 6×6 fica resolvida por uma prova geral muito mais forte quanto às hipóteses: é um teorema universal da aplicação de união.

Os censos anteriores continuam válidos como resultados computacionais e como confirmação de implementação, mas deixam de ser evidência necessária para a desigualdade. Os 20 casos de igualdade em 5×5 e os 30 casos em 6×6 são coerentes com a caracterização: suas fibras não unitárias têm tamanho 3.

A energia não fornece, sozinha, uma cota absoluta para \(\Delta\), pois \(E\) pode crescer junto com o tamanho das fibras. Assim, a conjectura principal
\[
\mu\leq2^{m-1}
\]
para famílias conectadas, cobridoras e com \(C_4\) continua em aberto.

## 4. Exemplos de igualdade e desigualdade estrita

- Dois geradores iguais \(B_1=B_2=\{x\}\): as fibras têm tamanhos \(1,3\), logo \(2E=3\Delta\).
- Três geradores iguais \(B_1=B_2=B_3=\{x\}\): as fibras têm tamanhos \(1,7\), logo \(2E-3\Delta=21>0\).

Esses exemplos também mostram por que a igualdade não pode ser presumida em toda família.

## 5. Verificação computacional

Foram adicionados:
- \`scripts/verify_stage583cz3ah7_298_universal_collision_energy.py\`
- \`scripts/tests/test_stage583cz3ah7_298_universal_collision_energy.py\`
- \`.github/workflows/verify-stage583cz3ah7-298.yml\`

A verificação enumera mapas de união pequenos, confirma a inexistência de fibras de tamanho 2 e verifica a identidade algébrica exata. Os testes são auxiliares de reprodutibilidade; a prova do teorema é o argumento de fechamento \(S,T\mapsto S\cup T\).

## 6. Correção de classificação científica

A partir desta etapa, a afirmação \(2E\geq3\Delta\) deve ser classificada como **teorema provado**, e não como conjectura auxiliar. A investigação deve deixar de tentar prová-la ou ampliá-la por enumeração.

A linha principal passa a exigir informação adicional sobre a estrutura das fibras, por exemplo:
- quais tamanhos de fibras são possíveis sob conectividade e cobertura;
- quantas fibras não unitárias existem;
- como os geradores formam coberturas minimais de cada união;
- quais configurações \(C_4\) impedem que o número de uniões ultrapasse \(2^{m-1}\).

## 7. Estado científico

**Provado:** toda fibra não unitária da aplicação de união tem pelo menos três elementos; identidade \(2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)\); desigualdade universal \(2E\geq3\Delta\); caracterização da igualdade.

**Computacionalmente homologado antes desta prova:** censos 5×5 e 6×6 das famílias com \(C_4\).

**Em aberto:** conjectura principal \(\mu\leq2^{m-1}\) sob as hipóteses estruturais do problema e classificação de seus casos de igualdade.
