# Etapa 576 — poda exata por comprimento no dicionário de van Kampen — 15/12/2026

## Objetivo

Introduzir uma poda algorítmica que seja exata relativamente ao dicionário finito de fecho normal da busca anterior. A intenção é reduzir consultas de pertinência sem eliminar qualquer candidato que poderia ser aprovado pelo teste atual.

## Fundamento lógico

O dicionário contém palavras livremente reduzidas obtidas como produtos de no máximo duas células conjugadas. Cada célula é um conjugado de um relator ou de seu inverso por palavra de comprimento até 2. O comprimento máximo observado entre todas as chaves do dicionário foi 28.

Logo, se a imagem livremente reduzida de algum relator tiver comprimento maior que 28, ela não pode ser igual a nenhuma chave do dicionário. Nesse caso, omitir a consulta de pertinência é uma poda exata para este teste finito — não uma aproximação do fecho normal completo.

A regra não afirma que palavras curtas pertencem ao fecho normal: elas continuam sujeitas à consulta explícita no dicionário.

## Busca

Mantivemos a classe da Etapa 575:
- três padrões de sinais;
- conjugadores dos geradores de comprimento até 2 (37 opções por gerador);
- 151.959 mapas;
- conjugadores das células e dos caminhos periféricos até comprimento 2;
- no máximo duas células por defeito;
- 49.279 palavras distintas no dicionário;
- comprimento máximo das chaves: 28.

## Resultado

| Medida | Resultado |
|---|---:|
| Mapas examinados | 151.959 |
| Candidatos descartados pela poda de comprimento | 129.291 |
| Consultas de dicionário evitadas (3 por candidato) | 387.873 |
| Consultas restantes de imagens dos relatores | 68.004 |
| Mapas aprovados no teste direto dos relatores | 0 |
| Mapas aprovados também na inversa | 0 |
| Levantamentos periféricos certificados | 0 |

A poda eliminou 43.097 mapas em cada padrão de sinais, correspondendo a aproximadamente 85,1% dos mapas examinados. Os 22.668 mapas restantes passaram pela consulta exata ao dicionário, mas nenhum teve todas as três imagens dos relatores aceitas.

Nenhum candidato passou ao teste da aplicação inversa ou ao transporte periférico simultâneo.

## Interpretação e limites

A poda é logicamente segura em relação ao dicionário finito: nenhuma palavra com comprimento reduzido superior a 28 pode ser membro desse dicionário. O teste mantém integralmente a classe de candidatos da Etapa 575 e o mesmo orçamento de células.

O ganho medido é de redução de consultas, não de ampliação do alcance matemático. Continuam sem decisão o fecho normal completo, automorfismos gerais e a existência de um homeomorfismo ambiente.

## Próxima etapa

Etapa 577: investigar condições necessárias mais fortes por cálculo de Fox e módulo de Alexander, tomando cuidado para distinguir obstruções no módulo de Alexander de uma classificação de automorfismos do grupo. As condições devem ser demonstradas necessárias para a classe estudada antes de serem usadas como poda.

## Homologação

- Verificador: `scripts/borromean_stage576_exact_length_pruning.py`.
- Certificado: `certificados/borromean_stage576_exact_length_pruning.json`.
- Workflow: `.github/workflows/borromean-stage576-exact-length-pruning.yml`.
- CI: run 49633967079, job verify, success.
