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

Os valores exatos são computados pelo verificador e registrados no certificado JSON gerado pela CI. Não se antecipa um resultado matemático antes da execução.

## Limites

O orçamento total quatro não equivale ao cubo de raio quatro independente: triplas com soma dos comprimentos maior que quatro ficam fora. O critério verifica imagens individuais de relatores até conjugação cíclica e inversão; sua falha não prova que o fecho normal não seja preservado por produtos arbitrários de conjugados.

Mesmo os mapas aceitos não constituem, por si, uma classificação de automorfismos nem uma demonstração de extensão geométrica. Permanecem pendentes a verificação de inversibilidade dos mapas eventualmente novos, o sistema periférico baseado completo e a extensão ao exterior do enlace.

## Reprodutibilidade

- Script: `scripts/borromean_stage420_simultaneous_conjugators_total_length_four.py`.
- Certificado: `certificados/borromean_stage420_simultaneous_conjugators_total_length_four.json`.
- Workflow: `.github/workflows/borromean-stage420.yml`.
- A execução da CI e o SHA do certificado serão registrados após a conclusão do workflow.

**Classificação:** enumeração exata finita de 746.544 candidatos no orçamento total quatro; não é classificação geral de automorfismos.
