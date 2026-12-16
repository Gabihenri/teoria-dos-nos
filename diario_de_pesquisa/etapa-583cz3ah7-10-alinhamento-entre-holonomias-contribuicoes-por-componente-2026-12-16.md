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


## Implementação, execução e homologação

**CI final:** [49906617248 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49906617248).  
**Artefato:** `17049666202`, `borromean-stage583cz3ah7-10-holonomy-alignment`.  
**SHA-256 ZIP:** `137f20c670d3a8acc38f83d96812af5f02dfa1c74c406702e7e943216b2af356`.  
**SHA-256 JSON:** `3ae6c2c369653759d4eec9748f655a8d457c6bd85836dd1c1f1c623912bd8bcd`, confirmado pelo manifesto interno do artefato.

A CI passou pelos seis testes sintéticos, baixou o censo fixo AH.7.1 e o artefato homologado AH.7.8, calculou os perfis e reconciliou classe a classe as contribuições líquidas com AH.7.8, dentro de 10^-12 bits. A execução final concluiu com sucesso e publicou o artefato.

### Resultados — grupo global (20.909 componentes)

As classes `00000000` e `11111111` apresentam alinhamento muito alto entre as holonomias:
- `00000000`: suporte positivo idêntico (186 componentes; Jaccard=1), sobreposição ponderada positiva 0,95646, Bhattacharyya 0,99857, cosseno 0,99991 e Spearman 1,00000. Para os módulos negativos, sobreposição ponderada 0,97439 e Jaccard 1.
- `11111111`: suporte positivo idêntico (143 componentes; Jaccard=1), sobreposição ponderada 0,97961, Bhattacharyya 0,99966, cosseno 0,99854 e Spearman 1. Os termos negativos também coincidem no único componente de suporte.

A classe `00101101` é o contraste mais forte:
- suporte positivo em H={1,4}: 20.758 componentes; em H={2,3}: 39; interseção: 38;
- Jaccard do suporte positivo: 0,001831;
- sobreposição ponderada positiva: 0,20318; Bhattacharyya: 0,40374; Spearman: 0,07137;
- apesar da divergência positiva, os módulos negativos têm suporte quase coincidente (105 de 106 componentes; Jaccard 0,99057) e sobreposição ponderada 0,85443.

Assim, a classe `00101101` não mantém o mesmo perfil de contribuição positiva nas duas holonomias, embora sua parte negativa tenha maior alinhamento. O resultado é compatível com a assimetria observada em AH.7.9, mas não identifica um mecanismo causal.

### Resultados — grupo de MI local positiva (284 componentes)

As classes dominantes mantêm alinhamento alto:
- `00000000`: sobreposição ponderada positiva 0,95987, Jaccard 1 e Spearman 1;
- `11111111`: sobreposição ponderada positiva 0,97847, Jaccard 1 e Spearman 1.

Para `00101101`, o alinhamento é intermediário e bem menor que o das classes dominantes: suportes positivos 178 e 39, interseção 38, Jaccard 0,21229, sobreposição ponderada 0,51990 e Spearman 0,43201. Os módulos negativos têm sobreposição ponderada 0,86984.

### Resultados — complemento de MI local nula (20.625 componentes)

Em H={2,3}, as contribuições célula-a-célula das classes `00000000` e `00101101` são nulas; em H={1,4}, são positivas e distribuídas, respectivamente, por 45 e 20.580 componentes. Portanto, os Jaccards dos suportes não nulos entre holonomias são zero. As métricas normalizadas (sobreposição ponderada, Bhattacharyya, cosseno e Spearman) são nulas/indefinidas por definição quando um dos vetores é zero; o artefato registra `null`, não um valor artificial.

### Síntese interpretativa

O alinhamento entre holonomias depende da classe D8 e do estrato:
1. Para `00000000` e `11111111`, os perfis positivos globais são quase idênticos entre holonomias, inclusive em suporte e ordenação.
2. Para `00101101`, o perfil positivo global é radicalmente diferente, com grande suporte em H={1,4} e suporte muito pequeno em H={2,3}; no grupo de MI local positiva, a diferença diminui, mas continua presente.
3. No complemento de MI local nula, H={2,3} não contém contribuição KL positiva ou negativa para essas classes, de modo que não existe um perfil a alinhar.

Essas conclusões são comparações determinísticas dos termos da distribuição empírica finita ponderada pelas decomposições brutas. Não são testes de significância, inferência IID, causalidade ou invariantes topológicos.
