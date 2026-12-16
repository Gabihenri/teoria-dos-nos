# Etapa 583-CZ.3-AH.7.15 — coortes de perfis estruturais e recorrência KL

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.14 encontrou associação descritiva moderada entre recorrência top-10 e heterogeneidade dos graus/rótulos, além de forte contraste de tamanho entre componentes que aparecem e os que nunca aparecem. O censo 583-AB contém assinaturas estruturais exatas de 40.709 componentes, agrupadas em 26 perfis.

A AH.7.15 pergunta se a recorrência interclasses se concentra em algumas dessas coortes de perfil e se o padrão é produzido por poucos componentes singleton ou por famílias repetidas de 35 ou mais componentes.

## Definição do perfil

Perfil estrutural exato (não confundir com classe de isomorfismo):
[
(r,c,e,H_R,H_C,H_{F_5}),
]
onde (r,c,e) são vértices-linha, vértices-coluna e arestas; (H_R,H_C) são histogramas completos de graus de cada lado; (H_{F_5}) é o histograma completo dos rótulos de coeficiente (1,2,3,4).

O perfil é serializado canonicamente e recebe SHA-256 estável. A multiplicidade 583-AB é a contagem de componentes com o mesmo perfil. Não se inferirá isomorfismo apenas da igualdade do perfil.

## Universo e cruzamento

- 40.709 componentes não triviais em 583-AB; 26 perfis exatos.
- 35.294 componentes com caminhos em AH.7.1; junção por raiz DSU operacional.
- 5.415 componentes 583-AB sem caminhos AH.7.1 ficam fora do universo C8 e são reportados separadamente.
- Recorrência AH.7.13: top-1/top-5/top-10 por raiz, classe D8, sinal e direção.

## Métricas por perfil

Para cada perfil no subconjunto AH.7.1:
- multiplicidade total no grafo e multiplicidade com caminhos;
- quantidade com C8 positivo e zero; soma e mediana de C8;
- soma de aparições top-1/top-5/top-10;
- quantidade e fração de componentes que aparecem pelo menos uma vez no top-10;
- aparições top-10 por componente;
- participação do perfil nas aparições top-10 e participação no universo de componentes; razão entre as participações (enriquecimento descritivo);
- distribuição das contagens top-10 por componente (incluindo zeros);
- raízes individuais com recorrência positiva.

Análise primária: grupo global, contribuições positivas, H={1,4} e H={2,3}. Análises secundárias: sinal negativo em módulo e grupo de MI local positiva; grupos aninhados não são replicações independentes. O complemento de MI local nula não tem classes elegíveis.

## Controles

- AH.7.1 fixo: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.13: run 49908566904, artifact 17050436602, JSON SHA-256 `cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d`.
- Reconciliar 26 perfis e 40.709 componentes em 583-AB; 35.294 raízes AH.7.1 cobertas; 5.415 sem caminhos; 20.909 C8 positivos e 14.385 C8 zero.
- Recalcular as contagens top-1/top-5/top-10 das listas por classe AH.7.13.
- Testes sintéticos para assinatura igual/diferente, multiplicidade, distribuição com zeros, soma de aparições, participação e enriquecimento.

## Limites

A unidade de agrupamento é um perfil de invariantes, não necessariamente uma classe de isomorfismo. Enriquecimento é uma razão descritiva, não um teste de significância. As listas AH.7.13 são truncadas em top-10; não se infere recorrência fora desse corte. Não há IID, causalidade, mecanismo topológico ou invariância demonstrados.
