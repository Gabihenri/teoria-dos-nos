# Etapa 65 — fonte KWZ21a, duas inversões do figure-eight e dados kht++ — 14/12/2026

**Estado:** nova fonte primária identificada e examinada. Ela melhora a rastreabilidade dos dados e revela uma ambiguidade topológica relevante, mas ainda não determina a identificação marcada dos quatro punctures na construção de \(T_b\).

## 1. A pista documental da própria publicação

Na discussão de \(T_{4_1}\), o artigo afirma que a cobertura dupla ramificada do tangle é o exterior do nó figure-eight e acrescenta que existem duas inversões fortes nesse nó; escolher a outra inversão produz o tangle espelhado. A distinção é essencial: a designação \(T_{4_1}\), isoladamente, não fixa qual das duas apresentações de tangle está sendo usada sem a convenção de orientação/espelhamento.

A nota da Tabela 1 e a nota da Tabela 2 apontam explicitamente para KWZ21a como fonte dos dados brutos e das orientações dos tangles usados para fixar a graduação absoluta em \(\delta\). A referência completa é a base de exemplos kht++:
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

## 2. Auditoria direta dos registros KWZ21a

As páginas individuais da base foram abertas:

### \(T_{4_1}\)
- Palavra Morse: r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
- Sufixo de orientação superior: ,1,0
- A página registra resultados de Bar-Natan e Khovanov multicurvas, com metadados de geração.

### \(T_b\)
- Palavra Morse: l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
- Sufixo de orientação superior: ,1,1
- A página também registra os resultados computados e metadados de geração.

Esses registros são fonte primária para as entradas computacionais e para as orientações superiores. O sufixo não é uma rotulagem dos quatro punctures da esfera de Conway. A palavra Morse, sem reconstrução certificada de cada fatia e sem a convenção de desenho recuperada, tampouco fornece por si só a bijeção geométrica que precisamos.

## 3. Resultado conceitual novo: a escolha da inversão importa

O artigo afirma que o exterior do figure-eight admite duas inversões fortes e que trocar uma pela outra substitui \(T_{4_1}\) pelo tangle espelhado. Portanto, antes de tentar transportar slopes entre as cópias na soma, é necessário fixar:
1. qual inversão forte determina o tangle representado na base;
2. qual orientação do tangle e qual convenção de espelhamento são adotadas;
3. como o puncture especial e os outros três punctures são identificados na parametrização \(S^2_{4,*}\).

A informação (1,0) nas extremidades superiores é insuficiente para responder a esses três itens.

## 4. Limite de acesso aos diagramas vetoriais

As páginas HTML da base exibem links para T_4_1-transparent.svg e T_b-transparent.svg, mas os arquivos SVG não foram acessíveis nesta sessão. Não extraímos coordenadas, cruzamentos ou correspondências visuais desses diagramas. O resultado negativo é registrado para evitar que uma leitura presumida da figura seja confundida com inspeção efetiva.

## 5. Consequência para a ação em slopes

A rotação plana padrão de 90 graus, na convenção \(v_{p/q}=(q,p)\), continua induzindo \(s\mapsto-1/s\). Porém, a existência de duas inversões fortes do figure-eight acrescenta uma escolha anterior à própria rotação: qual modelo marcado de \(T_{4_1}\) está sendo inserido na soma? Sem resolver essa escolha e a identificação das fronteiras, não há base para declarar que a ação efetiva de \(T_b\) seja \(s\mapsto-1/s\), sua conjugada, ou uma composição com reflexão.

## 6. Próxima investigação

- Obter os SVG por uma via alternativa legítima (repositório, espelho ou arquivo-fonte), sem substituir o diagrama por uma reconstrução imaginada.
- Examinar o artigo/preprint sobre inversões fortes e a enumeração de tangles para identificar qual inversão corresponde à palavra kht++ de \(T_{4_1}\).
- Verificar se a palavra Morse de \(T_b\) pode ser reconstruída integralmente a partir da definição formal de cada fatia do kht++, com rastreamento dos quatro extremos e certificação independente.
- Só então fixar a marcação de \(S^2_{4,*}\), obter a permutação dos punctures e calcular a ação projetiva em slopes.

## 7. Fontes primárias

- Kotelskiy, Watson e Zibrowius, Thin links and Conway spheres, §7.6, discussão de \(T_{4_1}\), Tabela 1 e Tabela 2; §7.8, construção de \(T_b\).
- Preprint: https://arxiv.org/abs/2105.06308
- Base KWZ21a: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página individual \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Página individual \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 8. Classificação

- **Fato textual confirmado:** o figure-eight admite duas inversões fortes; trocar a inversão produz o tangle espelhado.
- **Fato documental confirmado:** a publicação aponta KWZ21a para dados brutos e orientações; as duas páginas individuais foram consultadas.
- **Dados computacionais confirmados:** palavras Morse e sufixos superiores de \(T_{4_1}\) e \(T_b\).
- **Não demonstrado:** qual marcação dos quatro punctures e qual inversão forte identificam a operação de rotação da soma em \(T_b\).
- **Não acessado:** conteúdo vetorial dos SVG; nenhuma inferência geométrica foi extraída deles.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
