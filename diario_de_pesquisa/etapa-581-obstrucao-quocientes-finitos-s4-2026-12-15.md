# Etapa 581 — obstrução por quocientes finitos em S4 — 15/12/2026

## Objetivo

Testar por um método independente se os três representantes puros dos ciclos assinados da Etapa 580 definem endomorfismos do grupo de Wirtinger do enlace de Borromeu. Em vez de procurar preenchimentos de van Kampen, usamos representações do grupo em um grupo finito.

## Método

Enumeramos todas as atribuições dos três meridianos \(m_1,m_2,m_3\) a elementos de \(S_4\). Cada permutação é representada pela tupla \([p(0),p(1),p(2),p(3)]\), com composição de funções.

Uma atribuição é mantida se os três relatores \(R_1,R_2,R_3\) são enviados à identidade. Para cada representação resultante, testamos as imagens dos relatores sob os três mapas puros
\[
m_i\longmapsto m_{i+1}^{\varepsilon_i}
\]
e sob suas inversas explícitas.

O critério é rigoroso: se \(\rho(R_i)=1\) para todos os relatores, mas \(\rho(\phi(R_j))\ne1\) para algum relator, então \(\phi(R_j)\) não pertence ao fecho normal dos relatores. Logo \(\phi\) não induz um endomorfismo do grupo apresentado.

## Enumeração das representações

| Medida | Resultado |
|---|---:|
| Elementos de \(S_4\) | 24 |
| Atribuições examinadas | 13.824 |
| Homomorfismos que satisfazem os três relatores | 3.168 |
| Homomorfismos não abelianos | 2.664 |
| Homomorfismos abelianos | 504 |

## Resultado para os ciclos puros

Para cada um dos três padrões de sinais, foram encontradas 144 representações não abelianas que separam o mapa direto do grupo. O mesmo número separa a inversa explícita.

| Padrão de sinais | Representações não abelianas que separam o mapa | Representações que separam a inversa |
|---|---:|---:|
| \((1,-1,-1)\) | 144 | 144 |
| \((-1,1,-1)\) | 144 | 144 |
| \((-1,-1,1)\) | 144 | 144 |

O certificado contém testemunhas explícitas: as imagens dos três meridianos em \(S_4\) e as imagens não triviais dos relatores após cada mapa.

**Conclusão:** nenhum dos três ciclos assinados puros, nem sua inversa, desce a um endomorfismo do grupo de Wirtinger. Esta conclusão é mais forte que a ausência de certificados no orçamento de van Kampen: aqui há uma obstrução por quociente finito, não apenas uma busca limitada sem testemunha.

## Limites

- O resultado vale para os três mapas puros testados, não para mapas com conjugadores não triviais nas imagens dos meridianos.
- Não classifica o grupo de automorfismos do grupo de Borromeu.
- Não estabelece nem exclui, por si só, homeomorfismos ou isotopias que possam induzir outras ações periféricas.
- A ausência de obstrução em \(S_4\) para outro mapa não provaria que ele desce ao grupo.

## Homologação

- Verificador: `scripts/borromean_stage581_s4_finite_quotient_obstruction.py`.
- Certificado: `certificados/borromean_stage581_s4_finite_quotient_obstruction.json`.
- Workflow: `.github/workflows/borromean-stage581-s4-finite-quotient-obstruction.yml`.
- CI run 49638152538, job `verify`, success.
- Artefato CI: `borromean-stage581-s4-certificate`, SHA-256 `4a771847999e4d21a626272b80c7b52d18baa0a51` (ZIP digest recorded by GitHub: `4a771847999e4d21c6bb5446b6b1c37a6414bba7a65fb08b635cbe870196be14`).

## Próxima etapa

A Etapa 582 deve aplicar esta obstrução aos mapas com conjugadores não triviais. Começar por uma ou poucas representações testemunhas em \(S_4\) para filtrar a família delimitada; somente os sobreviventes devem ser testados contra a coleção completa de representações de \(S_4\) ou em quocientes finitos maiores.
