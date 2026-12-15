# Etapa 582 — filtro por quocientes finitos S4 para mapas conjugados — 15/12/2026

## Objetivo

Aplicar a obstrução de quociente finito da Etapa 581 à família limitada de mapas conjugados
\[
m_i\longmapsto w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
com os três padrões cíclicos de sinais e conjugadores livres reduzidos de comprimento até 2.

## Método

Para cada padrão, foi escolhida uma representação não abeliana explícita \(\rho:G\to S_4\), certificada pela Etapa 581. A representação anula os três relatores originais. Para cada tripla \((w_1,w_2,w_3)\), calculamos exatamente as imagens em \(S_4\) dos três geradores e, em seguida, de cada relator após a substituição.

Se algum relator tem imagem não identidade, o mapa candidato não pode induzir um endomorfismo do grupo apresentado. A recíproca não é válida: passar por uma representação selecionada não prova que o mapa desce ao grupo.

## Resultado

Há 37 conjugadores reduzidos por gerador e, portanto, \(37^3=50.653\) candidatos por padrão, totalizando 151.959.

| Padrão de sinais | Testados | Rejeitados | Não separados por esta representação |
|---|---:|---:|---:|
| \((+,-,-)\) | 50.653 | 44.247 | 6.406 |
| \((-,+,-)\) | 50.653 | 44.305 | 6.348 |
| \((-,-,+)\) | 50.653 | 44.247 | 6.406 |
| **Total** | **151.959** | **132.799** | **19.160** |

As contagens por relator são não exclusivas: um mesmo candidato pode falhar em mais de um relator. O certificado contém, para cada padrão, uma testemunha explícita da primeira rejeição.

## Interpretação

A obstrução selecionada elimina 132.799 candidatos (aproximadamente 87,4%). Restam 19.160 triplas de conjugadores que não foram separadas pelas três representações escolhidas.

Esses sobreviventes não são endomorfismos certificados. São apenas candidatos que passam por um filtro necessário, ainda incompleto. Não foi testada a família completa das 3.168 representações de \(G\) em \(S_4\), nem a existência de inversas, nem o transporte periférico.

## Homologação

- Verificador: `scripts/borromean_stage582_s4_conjugated_candidate_filter.py`.
- Certificado resumido: `certificados/borromean_stage582_s4_conjugated_candidate_filter.json`.
- Workflow: `.github/workflows/borromean-stage582-s4-conjugated-candidate-filter.yml`.
- CI run 49638601743, job `verify`, success.
- Artefato integral: `borromean-stage582-s4-conjugated-filter`.
- SHA-256 do JSON integral do artefato: `b125779eaaebf758881974df87160bf6ad3e8e1f6dee945f04b9119afc9675a8`.

## Próxima etapa

A Etapa 583 deve testar os 19.160 sobreviventes contra todas as representações válidas em \(S_4\) (3.168 homomorfismos). O teste será interrompido para cada candidato assim que uma representação separar algum relator. Só os sobreviventes a essa família completa poderão ser levados a quocientes finitos maiores ou a certificados de van Kampen.
