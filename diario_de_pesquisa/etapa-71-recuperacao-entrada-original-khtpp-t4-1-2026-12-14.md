# Etapa 71 — Recuperação da entrada original kht++ de T4_1 — 14/12/2026

**Estado:** recuperada por navegação direta no índice oficial do atlas kht++ a página original do exemplo \(T_{4_1}\), com palavra Morse, orientações superiores e saída das curvas. O resultado confirma a decomposição de KWZ24, mas não fornece a identificação marcada de todos os quatro punctures.

## 1. Fonte primária recuperada

Índice do atlas: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

Página específica: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html

A página registra a entrada:

    r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
    ,1,0

A página identifica o objeto como \(T_{4_1}\) e apresenta as saídas Bar–Natan e Khovanov do programa kht++.

## 2. Saída Khovanov efetivamente exibida

Na seção “Khovanov multicurve”, a saída lista:
- uma componente racional \(r(4)\);
- uma componente especial \(s_4(\infty)\), com graduação indicada \(\delta_-^3\);
- uma segunda componente especial \(s_4(\infty)\), com graduação indicada \(\delta_-^4\).

Assim, a saída computacional reproduz exatamente o tipo, slope e graduações da descrição de \(T_{4_1}\) em KWZ24. A notação do atlas omite o índice \(1\) da componente racional em algumas linhas, mas a classificação em KWZ24 é \(r_1(4)\).

## 3. O que a orientação ,1,0 significa — e o que não significa

A documentação kht++ explica que a lista final, separada por vírgulas, especifica as orientações das extremidades superiores do tangle, da esquerda para a direita: 1 indica orientação para cima e 0 para baixo.

Portanto, ,1,0 significa somente:
- extremidade superior esquerda: para cima;
- extremidade superior direita: para baixo.

Não especifica por si só:
- orientação das duas extremidades inferiores;
- ordem cíclica dos quatro punctures na fronteira;
- qual puncture é o puncture distinguido;
- quais arcos da parametrização de \(S^2_{4,*}\) correspondem aos arcos meridiano/longitude;
- a isotopia enquadrada que relacionaria a entrada kht++ ao representante preferido de KWZ22.

Não se deve inferir esses dados apenas da palavra Morse e da orientação superior.

## 4. Comparação com KWZ22 e KWZ24

KWZ24 descreve \(T_{4_1}\) com \(r_1(4)\) e duas componentes \(s_4(\infty)\). A página kht++ confirma essa saída computacional.

KWZ22, para o tangle preferido associado à inversão forte do figure-eight, registra \(r_1(0)\) e duas componentes especiais. Os autores explicitam que o enquadramento preferido é fixado pelas condições de fechamento e que o slope \(k\) da componente racional do invariante não é, em geral, a longitude racional do nó.

A diferença \(0\) versus \(4\) permanece uma diferença entre apresentações/parametrizações cuja relação ainda não foi reconstruída. A saída kht++ não resolve sozinha a mudança de marcação.

## 5. Limite da recuperação visual

A página HTML do atlas foi recuperada e seu conteúdo textual é legível. O link para o SVG transparente do diagrama está presente na página, mas o recurso SVG não foi acessível na consulta realizada. Logo, ainda não foi possível fazer rastreamento visual dos quatro endpoints diretamente a partir do SVG.

Não alegamos reconstrução geométrica completa. O resultado é uma recuperação documental da entrada e da saída computacional.

## 6. Próximos passos

1. Recuperar o SVG por outro caminho verificável ou localizar o arquivo de diagrama equivalente no repositório do kht++.
2. Consultar o código/documentação de parsing da palavra Morse para reconstruir o diagrama sem assumir o modelo simplificado de strands que falhou na etapa 63.
3. Fixar explicitamente a ordem cíclica dos endpoints, o puncture distinguido e os arcos da parametrização.
4. Comparar a marcação reconstruída com o representante preferido de KWZ22; só então determinar a matriz efetiva.
5. Repetir o procedimento para \(T_b\), mantendo distintas a rotação vertical da Figura 1 e a rotação de \(\pi/2\) da construção de \(T_b\).

## 7. Fontes

- kht++ atlas, página \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- kht++ atlas, índice ThinLinksAndConwaySpheres: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- kht++ input documentation: https://cbz20.raspberryip.com/code/khtpp/docs/input.html
- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, §§1–3, DOI 10.2140/obs.2022.5.223.
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §7.6 e Tabela 1, DOI 10.1112/S0010437X24007152.

## 8. Classificação

- **Fato confirmado:** a palavra Morse oficial de \(T_{4_1}\) é a transcrita acima.
- **Fato confirmado:** as orientações superiores são \((\uparrow,\downarrow)\).
- **Fato confirmado:** a saída kht++ tem \(r(4)\) e duas componentes \(s_4(\infty)\) em \(\delta_-^3,\delta_-^4\).
- **Fato confirmado:** a saída coincide com a descrição de KWZ24.
- **Não demonstrado:** a identificação completa dos quatro punctures e dos arcos marcados.
- **Não demonstrado:** a transformação de marcação que relaciona KWZ24 a KWZ22.
- **Não demonstrado:** a identificação da palavra com uma das duas inversões numeradas de Sakuma.

Pesquisa em andamento; sem alegação de originalidade ou prioridade. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
