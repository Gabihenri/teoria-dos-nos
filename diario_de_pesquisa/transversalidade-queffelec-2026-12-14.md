# Desenvolvimento — prova suave por transversalidade e comparação com a categoria PL (14/12/2026)

## Nova fonte localizada

H. Queffelec, “Reidemeister’s theorem using transversality”, *Bulletin of the Australian Mathematical Society* 111 (2025), no. 2, 356–367, DOI 10.1017/S0004972724000844. Preprint: arXiv:2406.18203 (26 jun. 2024).

A versão publicada confirma os dados bibliográficos e o preprint fornece o texto integral consultado.

## Estrutura matemática da prova

Queffelec considera uma família suave de embeddings f_t:S¹ → R³ e aplica transversalidade multijatos. Para uma projeção genérica, os diagramas regulares falham apenas em parâmetros excepcionais isolados. O texto identifica:

1. Falha de imersão da projeção em ponto simples: modelo local de cúspide; a passagem pelo parâmetro excepcional produz Reidemeister I.
2. Ponto triplo da projeção: evento isolado; o movimento relativo de uma das três ramas e o controle das alturas produzem Reidemeister III.
3. Tangência de dois ramos num ponto duplo: evento isolado; a passagem pelo parâmetro produz Reidemeister II.
4. Fora desses eventos, pontos simples e cruzamentos duplos transversais apenas se transportam, dando isotopia planar.
5. Multiplicidades superiores são genericamente excluídas por codimensão.

O artigo detalha o primeiro modelo com expansão de Taylor até ordens superiores e indica os argumentos para os outros dois.

## Comparação com Kawauchi

A fonte oferece uma análise local mais explícita que a frase “easy to check” no Teorema A.4 de Kawauchi. Ela confirma que os três tipos de eventos geométricos esperados correspondem aos movimentos I, II e III.

Entretanto, Queffelec trabalha em categoria suave C∞. A aplicação à família PL de disk moves não é automática. Para obter uma prova PL independente, ainda seria necessário construir uma suavização/perturbação relativa aos extremos e provar que ela preserva a isotopia e controla as projeções, ou desenvolver diretamente a análise combinatória dos 2-símplices.

## Alterações no repositório

- Referência bibliográfica de Queffelec adicionada à bibliografia.
- Nova seção comparativa adicionada ao capítulo PL.
- A ressalva de categoria foi mantida expressamente: o resultado suave ilumina os modelos locais, mas não fecha sozinho a demonstração PL.

## Classificação do avanço

- **Resultado clássico confirmado:** prova suave por transversalidade, publicada em 2025.
- **Compreensão local ampliada:** os três eventos genéricos e suas correspondências com RI, RII e RIII foram identificados na fonte.
- **Pendência:** ponte rigorosa entre a família PL de disk moves e a família suave genérica, com controle relativo dos extremos.
- **Não demonstrado:** reconstrução autônoma de todos os casos locais de Kawauchi em categoria PL.

Nenhuma alegação de originalidade.
