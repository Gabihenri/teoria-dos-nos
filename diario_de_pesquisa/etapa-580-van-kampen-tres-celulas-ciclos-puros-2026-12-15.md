# Etapa 580 — teste de van Kampen com três células para ciclos puros — 15/12/2026

## Objetivo

Ampliar o orçamento de preenchimento de van Kampen de duas para três células, sem expandir simultaneamente toda a família de 151.959 mapas. A triagem foi direcionada aos três representantes puros dos padrões cíclicos assinados examinados nas Etapas 571–579.

## Família e inversas

Foram testados os mapas
\[
\phi(m_i)=m_{i+1}^{\varepsilon_i},
\]
com índices cíclicos e padrões
\[
(1,-1,-1),\quad(-1,1,-1),\quad(-1,-1,1).
\]

Como são permutações cíclicas assinadas dos geradores livres, suas inversas são explícitas:
\[
\phi^{-1}(m_{i+1})=m_i^{\varepsilon_i}.
\]
Assim, esta etapa não usa uma fórmula conjectural para inverter mapas com conjugadores não triviais.

## Orçamento exato

- 3 mapas puros testados.
- Conjugadores das células: palavras livres reduzidas de comprimento até 2 (37 possibilidades).
- 3 relatores, cada um nas duas orientações: 222 células orientadas.
- Dicionário de palavras representáveis por até duas células: 49.279 palavras distintas.
- Para testar até três células, o verificador primeiro consulta o dicionário de até duas; depois separa cada célula possível como primeiro fator e consulta o restante no dicionário de até duas.
- Todas as operações usam redução livre exata.

## Resultado

| Medida | Resultado |
|---|---:|
| Mapas puros testados | 3 |
| Mapas cujas imagens preservaram todos os relatores no orçamento | 0 |
| Mapas cujas inversas preservaram todos os relatores no orçamento | 0 |
| Mapas aprovados nos dois sentidos | 0 |

Para os três padrões, as imagens diretas e inversas dos relatores não receberam testemunhas no dicionário de até três células.

## Interpretação

A ampliação de duas para três células não encontrou certificados para os três representantes puros. Isso reforça apenas a rejeição dentro deste orçamento finito. Não prova que os elementos correspondentes estejam fora do fecho normal completo, nem exclui automorfismos com imagens conjugadas não triviais.

O teste também não verifica o transporte simultâneo dos pares periféricos baseados. Não se afirma realização por homeomorfismo ou isotopia.

## Homologação

- Verificador: `scripts/borromean_stage580_pure_cycles_three_cell_van_kampen.py`.
- Certificado: `certificados/borromean_stage580_pure_cycles_three_cell_van_kampen.json`.
- Workflow: `.github/workflows/borromean-stage580-pure-cycles-three-cell-van-kampen.yml`.
- Execução: run 49637788162, job `verify`, success.
- A execução confirmou 3 mapas examinados, 0 aprovados nos dois sentidos e 49.279 palavras distintas no dicionário de até duas células, usado como base para o teste de três células.

## Próxima etapa

Não ampliar indiscriminadamente o produto de todas as células. A Etapa 581 deve auditar a ação dos mapas na apresentação por uma via independente (por exemplo, transformações de Nielsen/Whitehead ou invariantes de quocientes finitos), e só então selecionar candidatos para preenchimentos de maior área.
