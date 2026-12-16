# Etapa 583-CZ.3-AH.7.11 — decomposição da divergência entre suportes e pesos

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.10 mostrou alinhamento quase perfeito entre holonomias para as classes `00000000` e `11111111`, mas forte divergência positiva para `00101101`. No grupo global, esta última tem 20.758 componentes com termo positivo em H={1,4} e 39 em H={2,3}, com 38 em comum. A baixa sobreposição ponderada (0,20318) contrasta com a cobertura quase total do suporte menor (38/39). É necessário separar matematicamente a diferença de suporte da redistribuição de massa nos componentes compartilhados.

## Objeto e notação

Para cada grupo (global, MI local positiva e complemento de MI local nula), classe D8 w e sinal s, definir os vetores não negativos por componente:
- positivos: x_c=max(k(w,c,{1,4}),0), y_c=max(k(w,c,{2,3}),0);
- negativos em módulo: x_c=max(-k(w,c,{1,4}),0), y_c=max(-k(w,c,{2,3}),0).

Normalizar cada vetor pela própria massa total, quando positiva, obtendo p e q. Manter o universo comum de componentes do grupo, inclusive zeros.

## Decomposição de suporte e massa

Reportar:
- tamanhos dos suportes A={c:p_c>0}, B={c:q_c>0}, interseção e diferenças exclusivas;
- cobertura direcional |A∩B|/|A| e |A∩B|/|B|;
- fração de massa de p e q situada na interseção;
- massa exclusiva de cada holonomia;
- sobreposição ponderada O=Σ min(p_c,q_c), distância de variação total TV=½Σ|p_c−q_c| e controle |TV−(1−O)|<10^-12;
- decomposição da TV em massa exclusiva e redistribuição residual na interseção, com fórmula explícita e reconciliação algébrica.

Para separar redistribuição no suporte comum, condicionar p e q à interseção, se as duas massas nessa interseção forem positivas. Calcular a sobreposição condicional, Bhattacharyya, cosseno, Spearman e TV condicional. Se a interseção estiver vazia ou uma massa condicional for zero, retornar null.

Repetir a análise para os termos negativos em módulo, sem misturar sinais.

## Comparações prioritárias

1. `00101101`, global e grupo de MI local positiva: verificar se os 38 componentes compartilhados entre as holonomias carregam perfis semelhantes após condicionar à interseção, ou se a divergência restante é principalmente de pesos.
2. `00000000` e `11111111`: controles positivos com suportes coincidentes e alta sobreposição ponderada em AH.7.10.
3. Complemento de MI local nula: registrar explicitamente que H={2,3} tem vetor nulo, portanto as métricas normalizadas e a comparação condicional não são definidas; não substituir null por zero.

## Controles

- Reutilizar censo fixo AH.7.1 (run 49803451685, artifact 17008002286).
- Recalcular os termos assinados segundo a definição homologada AH.7.9.
- Reproduzir suportes e métricas AH.7.10 com tolerância 10^-12 nas massas e 10^-10 nas métricas normalizadas.
- Testar suportes idênticos, disjuntos, parcialmente sobrepostos, subconjunto estrito, massas exclusivas e perfis condicionais idênticos/divergentes.
- Confirmar simetria da TV e da sobreposição ponderada ao permutar holonomias; coberturas direcionais devem trocar de posição.
- Reconciliar classe a classe as contribuições líquidas com AH.7.8.

## Limites

A decomposição é uma identidade descritiva dos vetores empíricos finitos. Não representa inferência IID, teste estatístico, causalidade, relevância topológica individual ou invariância.


## Implementação e homologação

**CI final:** [49907391540 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49907391540).  
**Artefato:** `17048194003`, `borromean-stage583cz3ah7-11-support-weight-decomposition`.  
**SHA-256 ZIP:** `abdd2ce91491ed98f8f4c1cdfdecbb3fb8c591a355a800e0e3fcfad634c0c981`.  
**SHA-256 JSON:** `4b1f28556e4446ff9999ab02ea2d080782055e2946f99f01724087c55794eccf`, conferido com o manifesto interno.

A CI executou sete testes sintéticos e recalculou o censo fixo AH.7.1. As contribuições líquidas por classe/holonomia reconciliaram com AH.7.10 e os valores de informação mútua condicional com AH.7.8, dentro de 10^-12 bits. Todas as identidades TV = 1 − sobreposição ponderada e TV = parcela de suporte exclusivo + redistribuição no suporte comum foram verificadas. O resíduo máximo reportado para a decomposição TV ficou em escala de arredondamento de ponto flutuante.

## Resultados numéricos

### Classe D8 `00101101` — grupo global (20.909 componentes)

**Contribuições positivas:**
- Suportes: 20.758 componentes em H={1,4} e 39 em H={2,3}; interseção 38; diferenças exclusivas 20.720 e 1.
- Cobertura direcional: H={1,4} coberto por H={2,3}: 0,1831%; H={2,3} coberto por H={1,4}: 97,4359%.
- Jaccard: 0,00183053; sobreposição ponderada: 0,20317977; TV global: 0,79682023.
- Decomposição da TV: **0,45802231** atribuível à massa em suportes exclusivos e **0,33879792** à redistribuição de pesos nos componentes compartilhados.
- Fração da massa positiva situada na interseção: 21,2178% em H={1,4} e 87,1777% em H={2,3}.
- Condicionando aos 38 componentes compartilhados: sobreposição ponderada 0,73695865; TV condicional 0,26304135; Bhattacharyya 0,93875192; Spearman 0,99899950.

A conclusão é mais precisa que “suporte diferente”: a divergência total é formada por uma parcela de suporte exclusivo ligeiramente maior e uma parcela substancial de redistribuição. Além disso, quase toda a massa de H={2,3} está nos componentes compartilhados, mas somente cerca de um quinto da massa de H={1,4} está neles.

**Contribuições negativas em módulo:**
- Suportes: 106 e 105; interseção 105; Jaccard 0,99056604.
- TV global 0,14556678, dividida em 0,07278339 de massa exclusiva e 0,07278339 de redistribuição comum.
- Após condicionar aos componentes compartilhados, TV 0,01943486 e sobreposição ponderada 0,98056514.

### Classe `00101101` — grupo de MI local positiva (284 componentes)

**Contribuições positivas:**
- Suportes 178 e 39; interseção 38; diferenças exclusivas 140 e 1.
- Jaccard 0,21229050; TV global 0,48010082.
- Parcela de suporte exclusivo: **0,23130097**; redistribuição no suporte comum: **0,24879985**.
- Frações da massa na interseção: 66,5411% em H={1,4} e 87,1987% em H={2,3}.
- Condicionando aos 38 componentes compartilhados: TV 0,27024271, sobreposição ponderada 0,72975729 e Spearman 0,99899950.

Neste estrato, a divergência de pesos no suporte comum é ligeiramente maior que a parcela atribuível à exclusividade de suporte. A diferença entre as holonomias, portanto, não é explicada apenas pela presença/ausência de componentes.

**Contribuições negativas em módulo:**
- Suportes 106 e 105; interseção 105.
- TV global 0,13015795, repartida em 0,06507898 de suporte exclusivo e 0,06507898 de redistribuição.
- TV condicional no suporte comum: 0,03315690.

### Classes de controle

No grupo global, as classes `00000000` (186 componentes comuns) e `11111111` (143 componentes comuns) têm suportes positivos coincidentes. Logo, a parcela de suporte exclusivo é zero e toda a TV positiva decorre de redistribuição de pesos:
- `00000000`: TV = 0,04353699; sobreposição = 0,95646301.
- `11111111`: TV = 0,02039127; sobreposição = 0,97960873.

No complemento de MI local nula (20.625 componentes), H={2,3} tem vetor positivo nulo para `00101101` e `00000000`. A comparação normalizada é indefinida; o artefato preserva `null`. Para `00101101`, o suporte positivo é de 20.580 componentes somente em H={1,4}, sem interseção.

## Conclusão da AH.7.11

A divergência positiva da classe `00101101` tem duas fontes distintas, e sua importância muda conforme o estrato:
1. No grupo global, a parcela de suporte exclusivo (0,4580) é maior que a redistribuição dentro da interseção (0,3388).
2. No grupo de MI local positiva, a redistribuição no suporte compartilhado (0,2488) supera ligeiramente a parcela exclusiva (0,2313).
3. Para `00000000` e `11111111`, os suportes coincidem e a diferença remanescente é inteiramente de pesos.
4. No complemento de MI local nula, uma holonomia tem vetor nulo, não existindo comparação normalizada legítima.

A leitura é estritamente descritiva e finita. As decomposições são identidades algébricas dos perfis empíricos; não constituem inferência IID, teste de significância, causalidade ou invariância topológica.
