# Etapa editorial Livro Volume I — 005: modelo local de Reidemeister II

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** SVG vetorial TN-V-007 criado e integrado; revisão matemática independente pendente.

## 1. Objetivo

Construir uma figura individual para o movimento de Reidemeister II que explicite os dois estados, os dois cruzamentos transversais, a informação de sobre/baixo e a orientação das componentes.

## 2. Construção

Arquivo: diagramas/reidemeister-II.svg  
Inventário: TN-V-007  
Formato: SVG vetorial, 1400×620.

O estado inicial mostra dois arcos projetados disjuntos. O estado final mostra:
- o arco horizontal como sobrepassante nos dois cruzamentos;
- o segundo arco como subpassante nos dois pontos, com lacunas brancas;
- dois cruzamentos transversais;
- ambas as componentes orientadas da esquerda para a direita;
- sinais opostos nos dois cruzamentos sob essa convenção.

O SVG desenha primeiro o ramo inferior, abre as lacunas e desenha por último o ramo horizontal contínuo, para que a convenção de sobre/baixo seja visualmente inequívoca.

## 3. Checagem matemática preliminar

Com a orientação indicada, o ramo inferior atravessa a projeção horizontal em sentidos transversais opostos nos dois pontos. Portanto, os sinais dos cruzamentos são opostos, independentemente de qual dos dois sinais seja chamado positivo pela convenção adotada: a inversão decorre da mudança de sentido transversal.

A realização espacial pretendida é a de dois arcos disjuntos, com o arco horizontal mantido em altura superior ao outro. A figura é um esquema de projeção, não uma parametrização tridimensional nem uma prova completa da isotopia relativa à fronteira da bola. A revisão matemática independente continua necessária.

## 4. Integração

- diagramas/reidemeister-II.svg criado.
- docs/livro-volume-I/visual-inventory.md recebeu TN-V-007, legenda PT/EN e textos alternativos PT/EN.
- docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md recebeu a Figura 4.1 e a observação sobre os sinais opostos.
- manuscrito/en/ch04-reidemeister-moves-draft.md recebeu a referência correspondente.
- verificadores/book_volume_i_editorial_dossier.py passou a incluir o arquivo e verificar os metadados textuais de dois cruzamentos transversais e sinais opostos.
- A publicação Pages deve validar a presença do SVG.

## 5. Limites

O verificador checa existência, metadados SVG e declarações estruturais. Não verifica por análise geométrica automatizada a transversalidade real dos caminhos nem prova a isotopia espacial. O desenho permanece não aprovado para publicação.

## 6. Próxima ação

Auditar o desenho por coordenadas e, em seguida, preparar o modelo local de Reidemeister III com três ramos, três cruzamentos e uma ordem total de altura coerente. Não avançar a aprovação editorial de RII antes de revisão matemática independente.

## 7. Pesquisa AH

A frente científica permanece independente, com próxima referência AH.830. A identificação da colagem C15 e Wh(C15) continuam em aberto.

## 8. Homologação e publicação

- CI editorial run **53164115171**: concluído com sucesso; job **164631119572**, etapa “Verify editorial dossier” concluída com sucesso. A verificação inclui o novo SVG RII e seus metadados declarativos.
- GitHub Pages run **53164115107**: concluído com sucesso. Build, páginas essenciais, preparação do artefato e publicação passaram. O workflow incluiu testes para a presença de diagramas/reidemeister-II.svg e para as declarações de dois cruzamentos transversais e sinais opostos.
- A abertura direta da página pública do capítulo e do SVG pela ferramenta de navegação retornou erro interno de acesso. Portanto, confirmo a publicação pelo workflow e pelos testes do artefato, mas não afirmo inspeção visual independente.
- A CI verifica a estrutura e a declaração SVG; não certifica por si só a correção topológica nem a qualidade editorial da figura. TN-V-007 permanece não aprovado até revisão matemática independente.


## 9. Correção visual solicitada pelo autor

Após a conferência direta da versão pública, foram confirmados dois defeitos de legibilidade:
1. o rótulo “Before” estava sobreposto pelo arco superior no painel esquerdo;
2. as pontas de seta dos dois arcos se sobrepunham no lado direito do painel “After”.

Correções aplicadas ao SVG TN-V-007:
- o rótulo “Before” foi deslocado para uma faixa livre acima dos arcos;
- o arco superior do painel esquerdo foi reposicionado para não atravessar o rótulo;
- os extremos direitos do painel “After” foram separados: o arco horizontal termina em x=1260, y=300 e o arco inferior em x=1300, y=210;
- foram preservados os quatro extremos, os dois cruzamentos transversais, o arco horizontal sobrepassante nos dois e as orientações que dão sinais opostos.

A alteração é de layout e clareza gráfica; não modifica a configuração de cruzamentos pretendida. A revisão matemática independente permanece pendente.

## 10. Homologação da correção visual

- Verificador editorial atualizado para testar a posição do rótulo Before e as coordenadas distintas dos dois extremos/setas à direita.
- Pages passou a testar o mesmo SVG corrigido no artefato final.
- CI editorial da correção: run 53165073515 — sucesso, com a etapa de verificação estrutural aprovada.
- Publicação do SVG corrigido: run 53165073540 — sucesso; build, verificação das páginas essenciais e publicação concluídos.
- A ferramenta de navegação externa não conseguiu abrir a URL pública nesta sessão (erro interno); portanto, não posso declarar inspeção visual independente pós-correção. O sucesso do Pages e os testes do artefato confirmam que a versão corrigida foi construída e publicada, mas a inspeção no navegador precisa ser feita por uma sessão que consiga acessar a URL.

A correção preservou os quatro extremos, os dois cruzamentos transversais, o ramo horizontal como sobrepassante nos dois cruzamentos e os sinais opostos sob as orientações declaradas. A figura permanece pendente de aprovação matemática/editorial independente.

A execução efetiva foi confirmada:
- CI editorial **53165073515**, job **164634133072**, etapa “Verify editorial dossier”: sucesso.
- Pages **53165073540**: sucesso, incluindo a construção do site, os testes de presença e de coordenadas do SVG TN-V-007 e a publicação.


A publicação consolidada posterior também foi confirmada no Pages run **53166127691**, que inclui a versão TN-V-007 corrigida, os testes de layout do SVG e o novo dossiê do movimento III. A tentativa de abrir a URL pública exata do SVG nesta sessão retornou erro interno; não declaro inspeção visual independente.
