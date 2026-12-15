# Etapa 575 — ampliação do raio dos conjugadores dos geradores — 15/12/2026

## Objetivo

Ampliar de 1 para 2 o raio dos conjugadores dos geradores na busca de levantamento periférico simultâneo da Etapa 574, mantendo fixos os demais parâmetros. A mudança isolada permite medir o efeito desse raio sem confundir a análise com uma ampliação simultânea do orçamento de células.

## Classe e orçamento

Foram examinados mapas
\[
m_i\longmapsto w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
nos três padrões de sinais já estudados.

Parâmetros:
- palavras reduzidas dos conjugadores dos geradores: comprimento máximo 2, 37 opções por gerador;
- 37^3 = 50.653 mapas por padrão de sinais;
- 3 padrões, totalizando 151.959 mapas;
- conjugadores de caminho periférico: comprimento máximo 2;
- conjugadores das células de van Kampen: comprimento máximo 2;
- fatorizações do defeito: no máximo 2 células;
- dicionário de fecho normal: 49.279 palavras distintas.

Foram mantidas as palavras periféricas baseadas das Etapas 448–450 e a marcação comum auditada na Etapa 451. O teste periférico exige um único conjugador por toro para transportar simultaneamente meridiano e longitude. Antes disso, cada mapa deve preservar os três relatores e os três relatores sob a aplicação inversa no orçamento de van Kampen especificado.

## Resultado

| Padrão de sinais | Mapas | Passam os relatores no orçamento |
|---|---:|---:|
| (+,−,−) | 50.653 | 0 |
| (−,+,−) | 50.653 | 0 |
| (−,−,+) | 50.653 | 0 |
| **Total** | **151.959** | **0** |

Nenhum candidato passou sequer o teste direto dos relatores. Portanto, nenhum chegou à etapa de testar a aplicação inversa ou o transporte simultâneo dos três pares periféricos.

## Interpretação e limites

Aumentar o raio dos conjugadores dos geradores de 1 para 2 não produziu candidato elegível nesta família cíclica assinada e com o limite de duas células.

O resultado é uma exclusão finita e condicionada aos parâmetros listados. Não prova inexistência de automorfismos gerais, não decide pertinência ao fecho normal completo e não estabelece obstrução topológica independente para o transporte periférico.

## Próxima etapa

Etapa 576: evitar ampliar indiscriminadamente o raio. Desenvolver poda algébrica verificável a partir das imagens dos relatores e das restrições de abelianização/periferia; somente candidatos sobreviventes devem receber o teste caro de conjugação e fecho normal. Se não houver poda que preserve completude dentro da classe, registrar explicitamente essa limitação antes de aumentar o orçamento.

## Homologação

- Verificador: `scripts/borromean_stage575_simultaneous_based_peripheral_lift.py`.
- Certificado: `certificados/borromean_stage575_simultaneous_based_peripheral_lift.json`.
- Workflow: `.github/workflows/borromean-stage575-simultaneous-based-peripheral-lift.yml`.
- CI: run 49633603866, job verify, success.
