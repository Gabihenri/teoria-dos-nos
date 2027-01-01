# Etapa editorial Livro Volume I — 007: correção visual do Reidemeister III

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** correção aplicada; CI/Pages pendentes até execução verificável; revisão matemática independente pendente.

## 1. Problema relatado

Na conferência direta da versão pública de TN-V-008, foram identificadas duas sobreposições de pontas de seta:
- painel Before: duas setas próximas no extremo superior direito;
- painel After: duas setas próximas no extremo inferior direito.

As sobreposições prejudicavam a identificação dos extremos dos ramos.

## 2. Correção

No painel Before:
- o ramo C agora termina em (600,165);
- o ramo A termina em (600,275);
- o ramo B mantém seu extremo em (560,430).

No painel After:
- o ramo C termina em (1400,155);
- o ramo B termina em (1400,470);
- o ramo A horizontal termina em (1400,370).

A extensão dos ramos foi alterada somente depois dos cruzamentos relevantes. O ramo A do painel After permanece horizontal, evitando alterar a interseção com B. A ordem espacial A>B>C permanece declarada e representada; os gaps de subpassagem foram mantidos. Os três cruzamentos dois a dois continuam presentes em cada painel. O ponto triplo continua restrito à projeção crítica intermediária.

## 3. Integração

- diagramas/reidemeister-III.svg atualizado.
- docs/livro-volume-I/visual-inventory.md atualizado.
- docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md atualizado.
- manuscrito/en/ch04-reidemeister-moves-draft.md atualizado.
- verificadores/book_volume_i_editorial_dossier.py verifica as novas coordenadas dos extremos e a preservação do ramo horizontal.
- .github/workflows/pages.yml verifica os mesmos caminhos no artefato publicado.

## 4. Limites

Os testes automatizados verificam coordenadas declaradas, existência e metadados, não substituem uma análise topológica independente. A figura permanece não aprovada até a revisão matemática dos três movimentos.

## 5. Pesquisa

A prioridade permanece no livro. A pesquisa de Teoria dos Nós continua preservada; a identificação da colagem C15 e Wh(C15) permanece em aberto.

## 6. Homologação e publicação

- CI editorial run **53167613237**, job **164642129706**, etapa “Verify editorial dossier”: sucesso.
- GitHub Pages run **53167613462**, job **164642130950**: sucesso; construção, testes de páginas, validação das coordenadas corrigidas do TN-V-008, artefato e publicação concluídos.
- A tentativa de abrir diretamente a URL pública do SVG nesta sessão retornou erro interno de acesso. Assim, a publicação é confirmada pelo workflow e seus testes, mas não afirmo inspeção visual independente pós-correção.
- A correção de layout não altera os pontos de cruzamento declarados. A aprovação matemática continua pendente.

## 7. Confirmação do autor sobre TN-V-007

O autor confirmou que abriu a URL pública do Reidemeister II corrigido e verificou diretamente que o rótulo Before está livre e os extremos direitos estão separados. O inventário foi atualizado para registrar essa confirmação. TN-V-007 continua pendente de revisão matemática independente, embora a correção visual esteja validada.

## 8. Verificação adicional da geometria projetada

A conferência das coordenadas dos trechos lineares confirma a ordem dos três cruzamentos ao longo de cada ramo:

| Estado | Ramo A | Ramo B | Ramo C |
|---|---|---|---|
| Before | cruza B e depois C | cruza A e depois C | cruza B e depois A |
| After | cruza C e depois B | cruza C e depois A | cruza A e depois B |

Cada par tem um cruzamento transversal, e a ordem ao longo dos três ramos é invertida entre os dois estados. As lacunas estão posicionadas nos ramos subpassantes. A ordem de altura espacial A>B>C permanece constante. Esta é uma auditoria geométrica das projeções e da informação de sobre/baixo; não substitui uma prova formal de isotopia relativa à fronteira da região local.

## 9. Estado de acesso público

A URL pública exata foi solicitada à ferramenta de navegação, mas retornou erro interno de acesso. O workflow Pages confirma a publicação do arquivo corrigido; a inspeção visual pós-publicação permanece por confirmar externamente.

## 10. Homologação consolidada após integração editorial

- CI editorial mais recente **53169263818**, job **164647397893**: sucesso; as etapas “Verify editorial dossier” e “Audit Reidemeister crossing geometry” foram aprovadas.
- Pages mais recente **53169263805**, job **164647397999**: sucesso; build, verificação de páginas, artefato e deploy concluídos.
- A abertura direta da URL pública TN-V-008 foi tentada novamente após o deploy e retornou erro interno de acesso nesta interface. Portanto, publicação confirmada pelo Pages; inspeção visual independente pós-correção não confirmada por esta sessão.
