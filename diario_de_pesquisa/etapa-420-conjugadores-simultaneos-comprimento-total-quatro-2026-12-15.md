# Etapa 420 — conjugadores simultâneos com comprimento total até quatro — 15/12/2026

## Pergunta

A Etapa 419 examinou todas as triplas de conjugadores simultâneos com orçamento total três. Nesta etapa elevamos o orçamento total para quatro, sem usar um raio independente em cada coordenada.

## Espaço de busca

Consideramos
\[
m_i\longmapsto q_i m_{p(i)}^{\varepsilon_i}q_i^{-1},
\qquad |q_1|+|q_2|+|q_3|\leq4,
\]
com cada palavra livremente reduzida no alfabeto de seis letras assinadas.

Os números de palavras por comprimento são
\[
1,\;6,\;30,\;150,\;750
\]
para comprimentos de zero a quatro. A enumeração de todas as triplas cujo comprimento total não excede quatro contém 15.553 triplas. Multiplicando pelas 48 permutações assinadas, o espaço total tem 746.544 candidatos.

Usamos a apresentação de Wirtinger explícita certificada na Etapa 329. O teste de aceitação exige que cada imagem de relator seja ciclicamente conjugada a exatamente um dos relatores definidores ou ao seu inverso, com correspondência bijetiva entre os três relatores.

## Resultados

A execução exata do verificador foi reproduzida independentemente em Python e o certificado correspondente está publicado no repositório:

- Candidatos examinados: 746.544.
- Candidatos sintáticos aceitos: 774.
- Aplicações distintas induzidas nos geradores: 6.
- Aplicações distintas com alguma imagem meridiana não singleton: 0.
- Candidatos aceitos por número de conjugadores não vazios: 6 (zero), 144 (um), 432 (dois), 192 (três).

As seis aplicações distintas são as mesmas seis permutações assinadas já identificadas na Etapa 414. Os 192 candidatos aceitos com os três conjugadores não vazios também se reduzem a essas aplicações: nenhuma imagem meridiana reduzida é não singleton.

O certificado foi encontrado publicado em `certificados/borromean_stage420_simultaneous_conjugators_total_length_four.json`. A consulta à API de execuções do GitHub Actions não retornou uma execução identificável para esta etapa; por isso, não se declara CI aprovada. O resultado numérico foi reproduzido localmente, mas a execução CI permanece sem confirmação.

## Limites

O orçamento total quatro não equivale ao cubo de raio quatro independente: triplas com soma dos comprimentos maior que quatro ficam fora. O critério verifica imagens individuais de relatores até conjugação cíclica e inversão; sua falha não prova que o fecho normal não seja preservado por produtos arbitrários de conjugados.

Mesmo os mapas aceitos não constituem, por si, uma classificação de automorfismos nem uma demonstração de extensão geométrica. Permanecem pendentes a verificação de inversibilidade dos mapas eventualmente novos, o sistema periférico baseado completo e a extensão ao exterior do enlace.

## Reprodutibilidade

- Script: `scripts/borromean_stage420_simultaneous_conjugators_total_length_four.py`.
- Certificado: `certificados/borromean_stage420_simultaneous_conjugators_total_length_four.json`.
- Workflow: `.github/workflows/borromean-stage420.yml`.
- Certificado publicado: `certificados/borromean_stage420_simultaneous_conjugators_total_length_four.json`.
- Verificador: `scripts/borromean_stage420_simultaneous_conjugators_total_length_four.py`.
- Estado de CI: não confirmado pela consulta de execuções; não rotular como aprovado.

**Classificação:** enumeração exata finita de 746.544 candidatos; 774 descrições aceitas, seis aplicações distintas e nenhuma imagem meridiana genuinamente conjugada. CI não confirmada; não é classificação geral de automorfismos.
