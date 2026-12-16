# Etapa 583-CZ.3-AH.7.10 — alinhamento entre holonomias das contribuições por componente

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.9 mostrou que a classe D8 `00101101` no complemento de MI local nula distribui sua contribuição positiva por 20.580 componentes em H={1,4}, enquanto H={2,3} tem contribuição nula nesse estrato. Para as classes globalmente dominantes `00000000` e `11111111`, há concentração em subconjuntos menores. A próxima pergunta é se os mesmos componentes sustentam as contribuições em ambas as holonomias ou se os perfis de componentes mudam.

## Objeto

Para cada grupo (global, MI local positiva e complemento de MI local nula), classe D8 w e componente c, recuperar os termos assinados k(w,c,h) de AH.7.9 para h={1,4} e h={2,3}. Manter o universo completo de componentes do grupo, incluindo zeros.

## Métricas de alinhamento

Calcular separadamente para as partes positivas e negativas (neste último caso, usar módulos):
- Jaccard entre os suportes não nulos;
- Jaccard entre suportes positivos (e, separadamente, negativos);
- sobreposição ponderada entre vetores normalizados, sum_c min(p_c,q_c);
- coeficiente de Bhattacharyya, sum_c sqrt(p_c q_c);
- similaridade cosseno dos vetores de massa positiva;
- correlação de Spearman com postos médios para empates, apenas quando ambos os vetores têm variância de postos não nula.

Para termos negativos, repetir as métricas de sobreposição usando |k|. Para vetores de massa nula, retornar nulo nas métricas normalizadas, sem divisão por zero. Reportar também as massas totais positiva e negativa em cada holonomia, número de suportes e diferença entre as somas líquidas.

## Comparações prioritárias

Dar destaque às classes `00000000`, `11111111` e `00101101`, mas calcular o resultado para todas as classes ocupadas em pelo menos uma holonomia. Executar nos três grupos. O foco é determinar se a contribuição da mesma classe D8 é carregada pelos mesmos componentes nas duas holonomias, e se a resposta muda ao restringir aos 284 componentes de MI local positiva ou ao complemento.

## Controles

- Reutilizar o censo fixo AH.7.1 (run 49803451685, artifact 17008002286).
- Reutilizar a definição de k(w,c,h) da AH.7.9 e reproduzir, em cada grupo/classe/holonomia, as massas positiva, negativa e líquida já homologadas.
- Reconciliar as somas K_w(h) com o artefato AH.7.8 em tolerância absoluta de 10^-12 bits.
- Confirmar simetria das métricas de alinhamento ao trocar a ordem das holonomias.
- Testar suportes disjuntos, idênticos, parcialmente sobrepostos, vetores nulos e empates de postos.
- Não aplicar métricas de probabilidade aos termos assinados líquidos; normalizar apenas massas positivas e módulos das massas negativas.

## Limites

As métricas são descrições determinísticas dos componentes presentes no censo finito e ponderado por decomposições brutas. Não são estimativas IID, testes de significância, causalidade ou invariantes topológicos. Correlação entre perfis não demonstra mecanismo geométrico.
