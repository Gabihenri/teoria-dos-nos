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
