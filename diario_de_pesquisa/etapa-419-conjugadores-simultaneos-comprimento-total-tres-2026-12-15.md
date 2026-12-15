# Etapa 419 — conjugadores simultâneos com comprimento total até três — 15/12/2026

## Pergunta

As buscas anteriores examinaram conjugadores simultâneos de raio independente um (Etapa 415) e dois (Etapa 416), além da extensão de raio três para um único conjugador não vazio (Etapa 418). Resta testar, sem repetir esses espaços, combinações simultâneas com palavras maiores.

## Espaço de busca

Usamos as imagens
\[
m_i\longmapsto q_i m_{p(i)}^{\varepsilon_i}q_i^{-1},
\]
onde os três conjugadores são palavras livres reduzidas e satisfazem a restrição de orçamento total
\[
|q_1|+|q_2|+|q_3|\leq 3.
\]

No alfabeto de seis geradores assinados, existem 1, 6, 30 e 150 palavras reduzidas de comprimentos 0, 1, 2 e 3, respectivamente. A enumeração de todas as triplas com soma dos comprimentos até três fornece 1.963 triplas. Com 48 permutações assinadas, o total é
\[
48\cdot1.963=94.224
\]
candidatos.

Os três conjugadores podem ser não vazios simultaneamente: o caso (1,1,1) está incluído. As imagens dos meridianos são reduzidas exatamente; os relatores vêm da apresentação de Wirtinger certificada na Etapa 329.

O critério de aceitação permanece o mesmo das Etapas 415–418: cada imagem de relator deve ser ciclicamente conjugada a exatamente um relator definidor ou ao seu inverso, e a correspondência deve ser bijetiva.

## Resultados

- Candidatos examinados: 94.224.
- Candidatos sintáticos aceitos: 378.
- Aplicações distintas induzidas nos geradores: 6.
- Aplicações distintas com alguma imagem meridiana não singleton: 0.
- Candidatos aceitos distribuídos pelo número de conjugadores não vazios: 6 com zero; 108 com um; 216 com dois; 48 com três.

As seis aplicações distintas são exatamente as seis permutações assinadas já identificadas na Etapa 414. Embora 48 descrições aceitas tenham os três conjugadores não vazios, nenhuma produz uma imagem meridiana reduzida não singleton. Portanto, dentro do orçamento total três e do critério de relatores declarado, não aparece uma nova aplicação genuinamente conjugada.

## Limites lógicos

O orçamento total três não é o cubo de raio três independente: não permite, por exemplo, três conjugadores de comprimento três. A aprovação do teste de relatores fornece certificados para os mapas aceitos sob o critério definido; a rejeição não demonstra que o fecho normal não seja preservado por produtos arbitrários de conjugados.

Mesmo uma nova aplicação algébrica exigiria verificar que é automorfismo (incluindo inversa), comparar o sistema periférico baseado completo, transportar meridianos e longitudes dos quatro componentes e estabelecer a extensão geométrica pertinente. Nenhuma conclusão de isotopia ambiente decorre desta enumeração.

## Reprodutibilidade

- Script: `scripts/borromean_stage419_simultaneous_conjugators_total_length_three.py`.
- Certificado: `certificados/borromean_stage419_simultaneous_conjugators_total_length_three.json`.
- Workflow: `.github/workflows/borromean-stage419.yml`.
- CI: [49524091323](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49524091323), `success` (job `verify-stage419`; busca exata e publicação aprovadas).
- Certificado publicado pelo workflow: commit [`ade03a33913f6555f100b34f3ec51a0620f18817`](https://github.com/Gabihenri/teoria-dos-nos/commit/ade03a33913f6555f100b34f3ec51a0620f18817).

**Classificação:** enumeração exata finita de 94.224 candidatos; 378 descrições aceitas, seis aplicações distintas e nenhuma imagem meridiana genuinamente conjugada. Resultado limitado ao orçamento total três e ao critério de relatores; não é classificação geral de automorfismos.
