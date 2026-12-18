# AH.7.614 — coordenadas normalizadas candidatas dos seis ramos em G2

**Data:** 17/12/2026  
**Fonte primária:** imagens oficiais `exceptional_1.png` e `exceptional_2.png`, Carmi–Cohen, arXiv:2606.22410v1, §5.6, (G2).

## 1. Escopo e método

Nesta etapa foram abertas diretamente as duas imagens na fonte oficial. Ambas são rasterizadas em 1000×800 px no material servido pelo HTML. A circunferência verde foi usada somente como referência gráfica para localizar interseções aparentes dos traços com o destaque.

Para comparar imagens de escalas diferentes, usamos coordenadas normalizadas aproximadas:
[
u=(x-c_x)/r_x,qquad v=(y-c_y)/r_y,
]
onde ((c_x,c_y)) e ((r_x,r_y)) são centro e semieixos estimados da circunferência. O eixo (v) cresce para baixo, como nos pixels.

**Limite importante:** estes números são estimativas manuais a partir da imagem rasterizada, não medições de uma fronteira topológica definida pelos autores. Não devem ser usados como coordenadas exatas nem como certificado de planaridade.

## 2. Estimativas do painel 1

Imagem: `exceptional_1.png`. Circunferência estimada: centro ((477,465)), semieixos ((259,270)).

| Ramo candidato | Ponto de encontro aproximado em pixels | ((u,v)) normalizado |
|---|---:|---:|
| 1 | (256, 566) | (-0.85, 0.37) |
| 2 | (219, 460) | (-1.00, -0.02) |
| 3 | (700, 347) | (0.86, -0.44) |
| 4 | (733, 480) | (0.99, 0.06) |
| vertical superior | (643, 196) | (0.64, -1.00) |
| vertical inferior | (637, 735) | (0.62, 1.00) |

Os pontos indicam a passagem aparente de cada ramo pela circunferência verde. Em especial, a classificação dos ramos 3 e 4 é visual e pode depender da leitura de continuidade dos traços.

## 3. Estimativas do painel 2

Imagem: `exceptional_2.png`. Circunferência estimada: centro ((543,464)), semieixos ((353,350)).

| Ramo candidato | Ponto de encontro aproximado em pixels | ((u,v)) normalizado |
|---|---:|---:|
| 1 | (275, 650) | (-0.76, 0.53) |
| 2 | (191, 435) | (-1.00, -0.08) |
| 3 | (837, 293) | (0.83, -0.49) |
| 4 | (894, 493) | (1.00, 0.08) |
| vertical superior | (591, 114) | (0.14, -1.00) |
| vertical inferior | (553, 813) | (0.03, 1.00) |

O limite inferior da circunferência e a passagem do ramo vertical inferior estão próximos à borda da imagem; por isso, a estimativa desse ponto tem incerteza maior.

## 4. Comparação e resultado

A comparação sugere a persistência de seis ramos candidatos e dos quatro rótulos 1–4 entre os dois painéis. A ordem visual aproximada dos ramos em torno do destaque parece compatível com uma correspondência que preserve a disposição cíclica geral. Porém, não declaramos essa ordem como ordem cíclica dos portos de um disco: o círculo verde não foi definido como fronteira de suporte e a imagem não especifica os pontos de corte.

Há também variações de posição relativa que impedem inferir uma correspondência completa apenas por proximidade geométrica. Em particular, os dois ramos da strand vertical mudam de posição aparente no contorno; a identificação depende da continuidade e orientação dos traços, não de coordenadas isoladas.

## 5. O que pode e o que não pode ser concluído

**Pode ser concluído:** há seis encontros visuais candidatos entre ramos e a circunferência verde em cada painel; quatro deles são associados aos rótulos 1–4 e dois à strand vertical.

**Não pode ser concluído:** que esses encontros sejam os seis portos formais de um disco de Reidemeister; que a ordem cíclica esteja determinada; que a bijeção entre os estados preserve a fronteira; que os cruzamentos tenham a relação over/under necessária; ou que não existam outros arcos/crossings dentro da região.

Os valores de coordenadas são documentação auxiliar para uma inspeção futura. Eles não alimentam os verificadores estruturais de R3 nem alteram o estado do template G2.

## 6. Próxima etapa

A próxima etapa deve reconstruir a conectividade dos traços sem usar o círculo como fronteira: seguir cada ramo numerado e a strand vertical, identificar quais traços se conectam através de cada cruzamento e marcar explicitamente onde a leitura de sobreposição é ambígua. Só então será possível propor uma bijeção de portos fundamentada em continuidade, em vez de proximidade dos pontos.
