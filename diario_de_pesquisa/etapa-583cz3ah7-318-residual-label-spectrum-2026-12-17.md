# Etapa 583-CZ.3-AH.7.318 — espectro exato das obstruções residuais

**Data:** 17/12/2026  
**Branch:** main  
**Base confirmada:** AH.7.317, HEAD eb257c70637ca27f32c78203685bcf8c1f4d7e85; CI 50030188533 concluída com sucesso.

## 1. Pergunta

A AH.7.317 mostrou que, ao longo de uma aresta do grafo essencial, as obstruções residuais são comparáveis por inclusão. Na testemunha 10×10 da AH.316, as duas componentes têm rótulos constantes {2} e {7}.

Nesta etapa, fazemos a enumeração exata de todos os rótulos residuais possíveis na testemunha e separamos:
- o universo de rótulos permitidos pela inclusão em B_i;
- os rótulos efetivamente realizados por vértices essenciais;
- as componentes do grafo.

## 2. Universo local de rótulos

Mantemos os dados da testemunha AH.316:
\[
Z=511,\quad I=370,\quad i=7,\quad J=128.
\]
O gerador redundante é:
\[
B_7=\{2,7,9\}.
\]
Pelo lema anterior, todo rótulo residual não vazio deve ser subconjunto de B_7. Há exatamente:
\[
2^{|B_7|}-1=7
\]
rótulos não vazios permitidos:
\[
\{2\},\{7\},\{9\},\{2,7\},\{2,9\},\{7,9\},\{2,7,9\}.
\]

## 3. Enumeração exata das coberturas

Foram testados todos os \(2^{10}\) subconjuntos de índices, restringindo a cobertura interna a \(K\subseteq I\) e combinando cada K com a fatia externa fixa J.

A enumeração reproduz exatamente 18 coberturas internas:
\[
\begin{aligned}
\mathcal K_J=\{&
34,50,66,82,96,98,112,114,\\
&288,290,304,306,322,338,352,354,368,370
\}.
\end{aligned}
\]
Dessas, seis são essenciais:
\[
\mathcal E_J=\{66,82,96,112,322,338\}.
\]

O cálculo direto de
\[
M(K)=Z\setminus\left(
\bigcup_{j\in K\setminus\{i\}}B_j
\cup\bigcup_{j\in J}B_j
\right)
\]
dá:
\[
\begin{array}{c|c}
K&M(K)\\\hline
66&\{2\}\\
82&\{2\}\\
322&\{2\}\\
338&\{2\}\\
96&\{7\}\\
112&\{7\}
\end{array}
\]

Portanto, dos sete rótulos não vazios permitidos, somente dois são realizados:
\[
\boxed{\mathcal L_{\rm realized}=\{\{2\},\{7\}\}.}
\]
Os cinco rótulos restantes não aparecem nesta testemunha.

## 4. Quociente por rótulos e componentes

As arestas são:
\[
(66,82),(66,322),(82,338),(96,112),(322,338).
\]
Cada aresta preserva o rótulo residual. O grafo de vértices essenciais decompõe-se:
\[
\{66,82,322,338\}\sqcup\{96,112\}.
\]
Assim, nesta testemunha, o quociente por rótulos realizados tem dois vértices isolados, correspondentes a {2} e {7}; cada classe de rótulo coincide exatamente com uma componente conexa.

Importante: isso é uma propriedade desta instância. Em geral, rótulos comparáveis podem variar ao longo de um caminho e um mesmo componente pode conter mais de um rótulo.

## 5. Busca exploratória adicional

Foi executada uma busca pseudoaleatória determinística com semente 10318 sobre 25.000 famílias ordenadas 10×10. O filtro exigia família cobradora, grafo de sobreposição conexo e pelo menos um par C4. Para cada candidata, foram examinadas fibras duplas com diferença de um índice, fatias externas únicas e o grafo essencial correspondente.

Critério de interesse: três ou mais componentes, ou pelo menos duas componentes com ciclo-rank positivo.

**Resultado:** nenhum exemplo que satisfizesse esse critério foi encontrado nessa busca.

Isso é apenas evidência exploratória limitada ao tamanho, distribuição e orçamento amostrados; não constitui prova de impossibilidade.

## 6. Conclusões e estado lógico

**Demonstrado por enumeração exata na testemunha AH.316:**
1. Existem sete rótulos residuais não vazios permitidos por \(M(K)\subseteq B_7\).
2. Apenas dois são realizados pelos seis vértices essenciais: {2} e {7}.
3. As classes desses rótulos coincidem com as duas componentes \(C_4\) e \(K_2\).

**Demonstrado em geral anteriormente:** rótulos residuais em extremos de uma aresta são comparáveis por inclusão.

**Ainda aberto:**
- famílias com três ou mais componentes;
- várias componentes cíclicas;
- se o número de componentes pode atingir a largura máxima da ordem parcial de subconjuntos de \(B_i\);
- se uma componente pode conter vários rótulos residuais distintos;
- relação quantitativa entre componentes, \(|B_i|\) e \(n_Z\).

A busca negativa de 25.000 famílias não altera o estado lógico dessas questões.

## 7. Artefatos reproduzíveis

- Verificador: scripts/verify_stage583cz3ah7_318_residual_label_spectrum.py
- Testes: scripts/tests/test_stage583cz3ah7_318_residual_label_spectrum.py
- Workflow: .github/workflows/verify-stage583cz3ah7-318.yml

O verificador enumera as coberturas internas, extrai as essenciais, calcula cada obstrução diretamente dos geradores, verifica as sete possibilidades locais, o espectro realizado, as arestas e as componentes.

## 8. Próxima etapa AH.7.319

1. Construir busca dirigida por rótulos residuais com três elementos de B_i.
2. Procurar uma cadeia de rótulos comparáveis dentro de uma mesma componente.
3. Procurar antichains de tamanho três ou maior efetivamente realizadas.
4. Testar se a estrutura do grafo essencial pode ser limitada por propriedades da ordem de inclusão, sem presumir que rótulos distintos correspondem a componentes distintas.

A conjectura principal e a desigualdade \(P\ge D\) permanecem abertas.


## 9. Auditoria da CI

A primeira execução apontou uma inconsistência no verificador: a união de todos os geradores foi comparada com a união-alvo local Z=511. A família completa cobre o universo ambiente U=1023, enquanto Z é a união superior escolhida para a análise local. O teste foi corrigido para distinguir explicitamente U e Z.

A execução corrigida **50031123823** terminou com sucesso: certificado exato e testes unitários aprovados.

HEAD verificado no momento da validação: aa99f4069a13fb127b82fa9f4c55557477bb9997.
