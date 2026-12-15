# Etapa 278 — Auditoria do pullback e sistema integral de extensão ao núcleo — 15/12/2026

## 1. Correção da implementação da Etapa 277

A auditoria identificou um erro na rotina que associa uma aresta baricêntrica à aresta antiga cuja cochain deve ser avaliada. Para flags do tipo vértice–aresta, a célula inferior determina os dois extremos da imagem. Para flags do tipo aresta–face, porém, a aplicação de último vértice pode enviar o baricentro da aresta e o baricentro da face a dois vértices cuja aresta não é a célula inferior do flag.

A versão anterior usava a célula de aresta sempre que ela aparecia no flag, o que era incorreto nesse segundo caso. A rotina foi corrigida: agora identifica a aresta antiga pelos dois vértices-imagem dentro do triângulo de truncamento que contém o flag, e só então consulta a órbita de lado correspondente. Isso preserva a distinção entre arestas paralelas e entre ocorrências locais.

**Consequência de auditoria:** o argumento matemático abstrato do pullback de último vértice continua válido, mas as asserções computacionais da Etapa 277 não devem ser consideradas certificadas pela versão anterior. A versão corrigida ainda aguarda execução efetiva.

## 2. Existência abstrata da extensão global — argumento integral

A Etapa 273 determinou que a imagem da restrição
\[
i_s^*:H^1(M;\mathbb Z)\longrightarrow H^1(T_s;\mathbb Z)
\]
é o subgrupo de posto um gerado pela classe meridiana periférica \([u_\mu]\). Logo existe uma classe global \(\alpha\in H^1(M;\mathbb Z)\) tal que
\[
i_s^*(\alpha)=[U_\mu].
\]

Escolha um cociclo integral \(V\in C^1(M;\mathbb Z)\) que represente \(\alpha\). Como as classes das restrições coincidem, existe \(h\in C^0(T_s;\mathbb Z)\) com
\[
i_s^*V-U_\mu=\delta h.
\]
Estenda \(h\) a uma 0-cochain \(\widetilde h\in C^0(M;\mathbb Z)\), atribuindo valores arbitrários, por exemplo zero, aos vértices que não pertencem à fronteira strand. Então
\[
U=V-\delta\widetilde h
\]
satisfaz
\[
\delta U=0,\qquad i_s^*U=U_\mu.
\]

Portanto, **a existência de uma extensão integral exata está estabelecida abstratamente**, condicionada ao resultado de imagem da restrição já demonstrado na Etapa 273 e à identificação da fronteira como subcomplexo. O que ainda falta é construir explicitamente os 800 valores de \(U\) e exibir o certificado computacional.

Esse argumento também esclarece que exigir igualdade literal na fronteira não é uma obstrução adicional: qualquer representante global cuja classe restrita seja \([U_\mu]\) pode ser ajustado por uma coborda global de 0-cochain.

## 3. Sistema diofantino montado

Foi criado o script \`scripts/borromean_global_extension_system.py\`. Ele reutiliza o quociente semissimplicial canônico e os dados corrigidos da subdivisão periférica. O sistema que o script monta é:
\[
\sum_{e\subset\partial\sigma}[\sigma:e]\,U(e)=0
\quad\text{para cada 2-simplexo }\sigma,
\]
com os valores prescritos de \(U_\mu\) nas arestas da cúspide strand.

Dimensões previstas a partir das contagens do modelo já auditadas:
- núcleo: 128 vértices, 800 arestas, 1.248 faces e 576 tetraedros;
- subcomplexo strand: 72 vértices, 216 arestas e 144 faces;
- variáveis livres depois de fixar a fronteira strand: \(800-216=584\);
- equações de cociclo: 1.248;
- 144 equações de faces da própria fronteira devem reduzir a \(0=0\), caso a cochain periférica corrigida passe suas verificações.

O script exporta a matriz esparsa integral e o vetor do lado direito para \`borromean_global_extension_system.json\`, incluindo os IDs das arestas livres e das equações. Ele ainda não resolve o sistema.

## 4. Estado de verificação

A correção de código e o montador do sistema foram registrados no repositório. Os arquivos foram reabertos para conferir a presença da correção e da montagem.

**Não houve execução local nem execução de GitHub Actions reportada nesta etapa.** Assim:
- a existência abstrata é um resultado matemático deduzido da imagem da restrição da Etapa 273;
- a associação corrigida de flags e a montagem da matriz estão implementadas;
- a verificação das asserções, a exportação efetiva da matriz e a obtenção dos 584 valores inteiros ainda não foram executadas.

Não se deve anunciar uma cochain global explícita até que o sistema seja executado e todas as 1.248 equações sejam verificadas.

## 5. Próxima etapa — Etapa 279

1. Executar os scripts corrigidos em ambiente Python com SymPy/SageMath.
2. Conferir as 216 restrições de fronteira e as 144 equações periféricas.
3. Resolver o sistema integral, não apenas sobre \(\mathbb Q\).
4. Se uma solução \(U\in\mathbb Z^{800}\) for encontrada, verificar exatamente \(\delta U=0\) nas 1.248 faces e \(i_s^*U=U_\mu\) nas 216 arestas.
5. Registrar a solução integral e seu certificado reproduzível. Se não houver solução com os dados implementados, localizar a inconsistência antes de interpretar como obstrução topológica.

## 6. Classificação

Resultado teórico: existência abstrata de extensão integral, a partir da imagem da restrição cohomológica.

Resultado computacional: sistema integral de 1.248 equações em 584 variáveis livres preparado, mas ainda não executado nem resolvido.

A correspondência da cúspide strand com um índice específico \(m_i\) do diagrama de Meilhan continua pendente.
