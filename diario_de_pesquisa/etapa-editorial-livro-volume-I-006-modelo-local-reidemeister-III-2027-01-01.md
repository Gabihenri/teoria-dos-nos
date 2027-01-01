# Etapa editorial Livro Volume I — 006: modelo local de Reidemeister III

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** SVG vetorial TN-V-008 criado e integrado; CI/Pages desta etapa pendentes; revisão matemática independente pendente.

## 1. Objetivo

Criar uma figura individual para o movimento de Reidemeister III que explicite os três cruzamentos, a ordem de altura espacial e a distinção entre o ponto triplo da projeção crítica e uma interseção espacial.

## 2. Construção

Arquivo: diagramas/reidemeister-III.svg  
Inventário: TN-V-008  
Formato: SVG vetorial, 1500×700.

Três ramos orientados A, B e C são desenhados como segmentos lineares em cada painel. A ordem espacial é mantida:
- A acima de B;
- B acima de C;
- consequentemente, A acima de C.

Em cada estado, cada par de ramos cruza exatamente uma vez. As lacunas brancas indicam somente os ramos subpassantes:
- A é sobrepassante em A-B e A-C;
- B é sobrepassante em B-C;
- C é subpassante nos dois cruzamentos em que participa como ramo inferior.

O ramo A passa de um lado ao outro do cruzamento projetado B-C. A ordem total de altura não muda. O evento triplo ocorre apenas na projeção intermediária crítica; em R³, os três ramos permanecem em alturas distintas e não se intersectam.

## 3. Auditoria geométrica preliminar

Painel esquerdo:
- A é horizontal em y=250.
- B vai de (120,190) a (560,430).
- C vai de (120,430) a (560,190).
- Cruzamentos A-B, B-C e A-C ocorrem em (230,250), (340,310) e (450,250), respectivamente.

Painel direito:
- A é horizontal em y=370.
- B e C mantêm as mesmas retas projetadas.
- Cruzamentos A-C, B-C e A-B ocorrem em (1030,370), (1140,310) e (1250,370), respectivamente.

Em ambos os painéis, os três pontos são transversais e distintos. A mudança é a ordem dos cruzamentos ao longo de A: no painel esquerdo A encontra B antes de C; no direito encontra C antes de B. O cruzamento B-C permanece no interior da região triangular.

As coordenadas representam uma realização diagramática coerente com alturas espaciais constantes A>B>C. A figura é um modelo de projeção; não é uma parametrização completa do filme isotópico nem substitui uma demonstração local relativa à fronteira da bola.

## 4. Integração

- diagramas/reidemeister-III.svg criado.
- docs/livro-volume-I/visual-inventory.md recebeu TN-V-008, legenda e alt text PT/EN.
- docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md recebeu Figura 5.1.
- manuscrito/en/ch04-reidemeister-moves-draft.md recebeu a Figura 5.1 em inglês.
- verificadores/book_volume_i_editorial_dossier.py passou a testar a ordem de altura e a descrição do ponto triplo projetado.
- .github/workflows/pages.yml passou a verificar o SVG publicado e suas declarações essenciais.

## 5. Limites

A CI valida a presença do arquivo e suas declarações textuais, não a correção matemática de toda a geometria. A revisão independente deve conferir os cruzamentos, a continuidade dos três arcos, os gaps, a orientação e a interpretação do evento crítico. TN-V-008 não está aprovada para publicação.

## 6. Pesquisa AH

A frente científica permanece preservada e independente. A próxima referência AH é AH.830. A identificação da colagem C15 e Wh(C15) continuam em aberto.

## 7. Homologação e publicação

A CI editorial e o Pages desta etapa serão executados após a integração final do diário, dos índices e das verificações específicas do SVG TN-V-008. O estado permanece pendente até a consulta dos resultados efetivos dos workflows.


## 8. Homologação

- CI editorial run **53166127696**, job **164637491546**, etapa “Verify editorial dossier”: sucesso.
- GitHub Pages run **53166127691**, job **164637796378**: sucesso. Build, verificação de páginas essenciais, presença do SVG TN-V-008 e verificações das declarações de altura/ponto triplo passaram; publicação concluída.
- A URL pública do SVG ainda não foi aberta visualmente por esta sessão; a evidência de publicação é o workflow bem-sucedido e as verificações do artefato.
- A CI não prova a correção matemática completa do diagrama. TN-V-008 permanece não aprovada até revisão independente.
