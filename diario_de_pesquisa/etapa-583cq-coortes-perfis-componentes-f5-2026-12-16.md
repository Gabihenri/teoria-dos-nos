# Etapa 583-CQ — coortes de perfis exatos dos componentes

**Data:** 16/12/2026  
**Estado:** homologada; CI 49715534401 aprovada; artefato 16961426427 baixado e inspecionado.

## 1. Pergunta

A Etapa 583-CP encontrou déficits algébricos repetidos em muitos componentes. Esta etapa verifica se esses valores pertencem a perfis completos repetidos, e não apenas a uma coincidência no déficit.

## 2. Método e reprodução

Para cada componente não trivial foi calculada a assinatura exata
(rows, columns, edges, structural_rank, numeric_rank_f5, structural_nullity, algebraic_rank_deficit). O cálculo reproduziu a decomposição do grafo e duas eliminações gaussianas esparsas exatas sobre F5, com ordens determinísticas crescente e decrescente.

- Componentes totais: 647.441; não triviais: 40.709.
- Cobertura dos perfis: 40.709/40.709.
- Perfis exatos distintos: 26; perfis com repetição: 22.
- Posto estrutural global: 751.818.
- Posto algébrico exato em F5: 695.304.
- Déficit algébrico global: 56.514.
- Linhas escalares: 1.629.156; colunas: 791.676; coeficientes não nulos: 2.984.225.
- As duas reduções concordam em todos os postos por componente; ambas têm 331.470 linhas não nulas dependentes e nenhuma contradição.
- Tempo reportado: 71,129 s.

## 3. Coortes repetidas relevantes

Há uma família muito numerosa de blocos pequenos, com déficit zero ou um. Entre os perfis com déficit zero:
- 5.415 componentes de perfil (1 linha, 2 colunas, 2 arestas; posto F5 1);
- 5.415 de (2, 3, 4; posto F5 2);
- 5.235 de (3, 4, 6; posto F5 3);
- 3.735 de (4, 5, 8; posto F5 4).

Entre os perfis de déficit um, há coortes de 1.365 a 3.010 componentes, com dimensões e números de arestas distintos. Além disso, aparecem famílias de 35 componentes por perfil em escalas maiores:
- 35 componentes de perfil (669 linhas, 562 colunas, 1.850 arestas), déficit 87;
- 35 de (1.144, 843, 3.056), déficit 87;
- 35 de (1.201, 930, 4.564), déficit 92;
- 35 de (1.618, 1.230, 4.500), déficit 105;
- 35 de (1.619, 1.124, 4.262), déficit 87;
- 35 de (1.886, 1.325, 6.576), déficit 92;
- 35 de (2.382, 1.791, 7.507), déficit 69;
- 35 de (2.571, 1.720, 8.588), déficit 92.

Os quatro maiores componentes permanecem perfis únicos neste agrupamento: déficits 2.991, 2.686, 2.686 e 2.686. A etapa, portanto, encontra repetição exata em 22 perfis, mas não reduz os quatro blocos gigantes a uma mesma classe.

## 4. Distribuição global do déficit

- Déficit 0: 19.845 componentes.
- Déficit 1: 20.580 componentes.
- Déficit 69: 35 componentes.
- Déficit 87: 105 componentes.
- Déficit 92: 105 componentes.
- Déficit 105: 35 componentes.
- Déficit 2.686: 3 componentes.
- Déficit 2.991: 1 componente.

A soma ponderada é 56.514, reproduzindo o resultado da Etapa 583-CP.

## 5. Interpretação

O resultado demonstra coortes de componentes com perfis completos idênticos segundo sete invariantes combinatórios e algébricos. A repetição em blocos de 35, em particular, é uma regularidade quantitativa forte que merece investigação de simetria ou periodicidade no sistema de origem.

**Não** se conclui que componentes com o mesmo perfil sejam isomorfos como grafos bipartidos, que suas matrizes sejam equivalentes por permutação ou transformação de base, nem que exista uma simetria geométrica/global. Igualdade de perfil é uma classificação por invariantes, não um certificado de isomorfismo.

## 6. Limites e próxima etapa

A análise é álgebra linear exata sobre F5 aplicada à matriz exportada. Não produz base canônica do núcleo nem demonstra conjugação não linear ou levantamento às representações originais.

Próximo passo: aplicar refinamento de cores bipartido (Weisfeiler–Leman) com graus e rótulos de coeficientes em F5, primeiro às coortes repetidas e depois aos blocos de déficit alto. Isso separará componentes que compartilham o perfil agregado, sem afirmar isomorfismo quando o refinamento não for conclusivo.

**Reprodutibilidade:** workflow `.github/workflows/verify-stage583cq.yml`; script `scripts/borromean_stage583cq_coortes_perfis_componentes_f5.py`; artefato `borromean-stage583cq-repeated-component-profiles`.  
**Hashes de entrada:** source `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`; equações comprimidas `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
