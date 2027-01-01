# Etapa editorial Livro Volume I — 008: auditoria geométrica e exportação de produção

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** auditoria geométrica reproduzida em CI; seis exportações PDF/EPS geradas e validadas como artefato; revisão externa e aprovação editorial final pendentes.

## 1. Auditoria geométrica preliminar

Foi criado verificadores/reidemeister_diagram_geometry.py e integrado ao workflow editorial.

- RI: o determinante das tangentes declaradas no ponto duplo é 1300, diferente de zero; o cruzamento local é transversal. A variante espelhada do curl ainda não tem figura própria, e a ausência de outros cruzamentos no traçado completo requer revisão visual independente.
- RII: as interseções com o ramo horizontal ocorrem em (900,300) e (1242.5,300). As tangentes dos subpassantes são proporcionais a (60,270) e (75,-270); com sobrepassante horizontal, os determinantes têm sinais opostos (+270 e −270).
- RIII: a aproximação poligonal tem exatamente um cruzamento por par em cada estado. Before: A-B (230,250), B-C (340,310), A-C (450,250). After: A-C (1030,370), B-C (1140,310), A-B (1250,370). A ordem dos cruzamentos se inverte ao longo de A, B e C; a ordem de alturas A>B>C é mantida. O ponto triplo é somente o evento da projeção crítica intermediária.

A auditoria computacional não é prova de isotopia ambiente nem substitui revisão topológica independente.

## 2. Exportações PDF/EPS

Foi criado o script scripts/export_reidemeister_production.sh, baseado em Inkscape, e o workflow .github/workflows/reidemeister-production-exports.yml.

Execução de produção:
- Run **53168250141** — sucesso.
- Job **164644152537** — sucesso.
- Etapas Install Inkscape, Export vector production files, Validate PDF and EPS files e Upload production exports — todas concluídas com sucesso.
- Artefato: volume-i-reidemeister-production-pdf-eps, ID **18413212777**.
- O artefato contém PDF e EPS para RI, RII e RIII; retenção até 2027-04-01.
- Os binários são entregues como artefato do workflow; SVGs permanecem como fontes versionadas no repositório.

## 3. Limites e próximos passos

1. Obter revisão matemática independente dos três SVGs e dos PDFs/EPS.
2. Avaliar uma figura espelhada para o movimento I.
3. Inspecionar diretamente a versão pública corrigida de TN-V-008; o navegador usado nesta sessão retornou erro interno.
4. Confirmar com a editora as especificações finais de produção, fontes, dimensões e eventuais requisitos de EPS/PDF.

Nenhum diagrama está liberado para submissão apenas com base na auditoria automatizada.

## 4. Pesquisa científica

A frente científica permanece separada e preservada. A identificação da colagem C15 e Wh(C15) continua em aberto.

## 6. Homologação consolidada do dossiê e do site

- CI editorial run **53169263818**, job **164647397893**: sucesso, incluindo a auditoria geométrica automatizada.
- GitHub Pages run **53169263805**, job **164647397999**: sucesso, incluindo a página da auditoria matemática e a documentação das exportações PDF/EPS.
- A tentativa de abrir o SVG público TN-V-008 após o deploy retornou erro interno nesta interface; a publicação está confirmada pelo workflow, mas a inspeção visual final precisa de confirmação no navegador do autor.
