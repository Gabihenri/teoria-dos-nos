# Etapa 62 — auditoria das entradas kht++ e das orientações de fronteira — 14/12/2026

**Estado:** entradas primárias de \(T_{4_1}\) e \(T_b\) localizadas na base KWZ21a/kht++; convenção de orientação decodificada; marcação do puncture especial e identificação geométrica da rotação ainda não recuperadas.

## 1. Fonte de dados primária

O artigo de Kotelskiy–Watson–Zibrowius remete explicitamente à base KWZ21a para os dados brutos e as orientações dos tangles usados para fixar a graduação absoluta. A referência bibliográfica aponta para o atlas de exemplos do kht++.

A página do autor Claudius Zibrowius identifica o kht++ como programa para calcular invariantes de Khovanov e Bar-Natan de links e tangles. A documentação do programa explica o formato dos arquivos de entrada.

## 2. Entrada publicada para T_{4_1}

A página kht++ de \(T_{4_1}\) apresenta:

\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
seguido por:
\[
\texttt{,1,0}.
\]

A palavra é a apresentação de Morse do tangle por fatias elementares. A documentação define a lista final como orientações das extremidades superiores, da esquerda para a direita, com \(1=\uparrow\) e \(0=\downarrow\). Logo, as duas extremidades superiores de \(T_{4_1}\) estão orientadas, nessa ordem, como \((\uparrow,\downarrow)\).

## 3. Entrada publicada para T_b

A página kht++ de \(T_b\) apresenta:

\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
seguido por:
\[
\texttt{,1,1}.
\]

Pela mesma convenção documentada, as duas extremidades superiores de \(T_b\) estão orientadas como \((\uparrow,\uparrow)\).

## 4. Consequência e limite

Há uma diferença efetiva entre os dados orientados publicados:

\[
T_{4_1}: (\uparrow,\downarrow),
\qquad
T_b: (\uparrow,\uparrow).
\]

Isso não é uma contradição com a construção de \(T_b\) como soma de duas cópias de \(T_{4_1}\), uma delas rotacionada por \(\pi/2\). A rotação e a identificação de fronteira podem alterar a orientação induzida nas extremidades que aparecem como superiores no diagrama final. Mas essa explicação só será aceita depois de reconstruirmos a identificação geométrica.

A diferença também não permite, sozinha, identificar qual extremo é o puncture especial \(*\). O formato .kht documenta as orientações das extremidades superiores e a palavra de Morse; não declara, na página consultada, uma marcação explícita do puncture especial nem uma correspondência rotulada dos quatro extremos com a parametrização \(S^2_{4,*}\).

## 5. Verificação metodológica

A documentação do kht++ estabelece:
- as letras \(x,y\) representam cruzamentos elementares;
- \(l,r\) representam caps orientados à esquerda e à direita;
- \(u\) representa cup;
- o índice indica a posição da fatia, contada da esquerda;
- a orientação inicial das extremidades superiores é listada da esquerda para a direita;
- \(1\) significa seta para cima e \(0\), seta para baixo.

Portanto, a leitura de \((1,0)\) e \((1,1)\) é direta da convenção documentada, e não uma inferência visual dos desenhos.

## 6. Próxima etapa

A reconstrução deve agora partir das duas palavras de Morse e dos diagramas SVG associados, buscando:
1. a ordem dos quatro extremos na fronteira de cada tangle;
2. quais dois extremos são superiores no diagrama e quais são inferiores;
3. a orientação de cada componente ao longo das fatias;
4. a identificação do puncture especial em cada cópia;
5. o mapa de identificação da fronteira que implementa a soma e a rotação.

A diferença das orientações superiores é uma restrição de consistência para qualquer mapa proposto. Não determina sozinha uma permutação dos quatro punctures nem a matriz projetiva.

## 7. Referências

- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), referência KWZ21a na bibliografia; Tabelas 1 e 2.
- Base KWZ21a/kht++: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Entrada de \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Entrada de \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html
- Documentação de entrada do kht++: https://cbz20.raspberryip.com/code/khtpp/docs/Input.html

## 8. Classificação e ressalvas

- **Fato primário confirmado:** os dois arquivos .kht e suas palavras de Morse.
- **Fato documentado:** os sufixos codificam as orientações das extremidades superiores, da esquerda para a direita.
- **Fato derivado diretamente:** as orientações superiores são \((\uparrow,\downarrow)\) para \(T_{4_1}\) e \((\uparrow,\uparrow)\) para \(T_b\).
- **Não demonstrado:** puncture especial, permutação dos quatro extremos e ação em slopes da rotação usada na soma.
- **Não demonstrado:** identificação dos sete rótulos A3, B2, C2, C3, D2, E2 e E3.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Não confundir orientações das extremidades superiores do input com uma rotulagem completa dos quatro punctures. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
