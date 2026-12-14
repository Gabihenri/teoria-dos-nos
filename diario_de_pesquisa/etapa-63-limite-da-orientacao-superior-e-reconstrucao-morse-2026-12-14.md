# Etapa 63 — limite da orientação superior e reconstrução Morse — 14/12/2026

**Estado:** páginas primárias de \(T_{4_1}\) e \(T_b\) verificadas; semântica dos sufixos de orientação confirmada; não foi possível derivar a permutação dos quatro extremos apenas dos sufixos e das palavras sem uma reconstrução geométrica completa das fatias.

## 1. Recuperação das páginas exatas

A página de \(T_{4_1}\) foi localizada no índice oficial do atlas kht++:
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html

Ela apresenta a palavra de Morse
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
e o sufixo de orientação
\[
\texttt{,1,0}.
\]

A página de \(T_b\):
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

apresenta
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
e o sufixo
\[
\texttt{,1,1}.
\]

## 2. Semântica exata dos sufixos

A documentação oficial de entrada do kht++ diz que a lista final de zeros e uns especifica a orientação de cada extremidade superior do tangle, em ordem da esquerda para a direita:
- \(1\): extremidade aponta para cima;
- \(0\): extremidade aponta para baixo.

Assim, a leitura confirmada é:
\[
\operatorname{or}_{\mathrm{top}}(T_{4_1})=(\uparrow,\downarrow),
\qquad
\operatorname{or}_{\mathrm{top}}(T_b)=(\uparrow,\uparrow).
\]

**Restrição de escopo:** são orientações das extremidades superiores do diagrama Morse, não uma enumeração das quatro extremidades do Conway tangle na esfera de fronteira. A lista não fornece, sozinha, a orientação dos dois extremos inferiores, a ordem cíclica dos quatro punctures ou a identificação do puncture especial \(*\).

## 3. Auditoria da tentativa de reconstrução combinatória

A documentação descreve as fatias \(x,y,l,r,u\), a ordem vertical das fatias e os índices contados da esquerda. Contudo, uma reconstrução automática exige interpretar corretamente como as posições e os extremos da faixa são tratados nas operações de cap/cup e como o diagrama é fechado na fronteira.

Uma interpretação simplificada que trate cada cruzamento como mera transposição de uma lista de fios e cada \(l/r\) como remoção de dois elementos de uma lista inicial de apenas duas extremidades superiores falha já na primeira fatia \(r_1\) de \(T_{4_1}\). Isso mostra que tal simplificação não é um modelo certificado do formato do programa. Não a usamos para inferir permutações ou orientações inferiores.

A documentação também informa que, quando uma fatia conecta extremos com orientações incompatíveis, o programa pode alterar a orientação de uma das componentes para compatibilizá-las. Portanto, a orientação deve ser propagada com as regras efetivas de cada fatia, e não por uma suposição de que os rótulos de orientação permanecem invariantes ao longo de qualquer conexão.

## 4. Consequência para a rotação e a soma

A diferença entre os pares superiores \((\uparrow,\downarrow)\) e \((\uparrow,\uparrow)\) permanece um dado válido e útil. Porém, ainda não determina qual extremo de \(T_{4_1}\) se torna qual extremo de \(T_b\) depois da rotação e da soma.

Para obter a identificação, é necessário um dos seguintes dados primários:
1. os desenhos SVG dos diagramas de entrada com todos os quatro extremos identificados;
2. uma tabela explícita de correspondência entre as extremidades das duas cópias de \(T_{4_1}\) na soma;
3. a descrição completa da parametrização da fronteira, incluindo puncture especial e orientação, aplicada a cada cópia.

A Figura 1 do artigo define a convenção geral de colagem; a seção 7.8 descreve a rotação de \(\pi/2\) na construção de \(T_b\). Não se presume que as duas operações tenham a mesma identificação marcada.

## 5. Próxima etapa

A próxima investigação será feita diretamente sobre a geometria da soma: recuperar a figura original da seção 7.8 em alta resolução, verificar quais arcos são colados e comparar as orientações superiores com a parametrização padrão \(S^2_{4,*}\). Se o artigo não fornecer a identificação marcada, o resultado será registrado como indeterminado, sem completar a permutação por conjectura.

## 6. Fontes

- Página primária kht++ de \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Página primária kht++ de \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html
- Documentação oficial de entrada: https://cbz20.raspberryip.com/code/khtpp/docs/Input.html
- Documentação da opção de orientação superior: https://cbz20.raspberryip.com/code/khtpp/docs/main_8cpp.html
- Kotelskiy, Watson e Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), Figura 1, Tabelas 1 e 2, seção 7.8.

## 7. Classificação e ressalvas

- **Fato primário confirmado:** palavras de Morse e sufixos de orientação publicados para \(T_{4_1}\) e \(T_b\).
- **Fato documentado:** os sufixos descrevem somente as extremidades superiores, da esquerda para a direita.
- **Fato derivado:** os pares superiores são \((\uparrow,\downarrow)\) e \((\uparrow,\uparrow)\), respectivamente.
- **Não demonstrado:** orientação dos extremos inferiores, correspondência rotulada dos quatro extremos, puncture especial e ação efetiva em slopes.
- **Não demonstrado:** identificação de A3, B2, C2, C3, D2, E2 e E3.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Não confundir orientação superior da apresentação Morse com orientação completa da fronteira do Conway tangle.
