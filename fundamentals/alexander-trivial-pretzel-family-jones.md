# Família de pretzels com Alexander trivial: auditoria exata do Jones

## Teorema publicado

Ryan A. Landvoy, “The Jones polynomial of pretzel knots and links”, *Topology and its Applications* 83 (1998), 135–147, Proposição 5.1, demonstra que
[
P(c,-2c-1,-2c+1)
]
tem polinômio de Jones não trivial para todo inteiro ímpar (c<-1). O texto registra que a família tem polinômio de Alexander trivial e que (P(-1,1,3)) é o nó trivial.

A prova de Landvoy reduz a hipótese de Jones trivial à igualdade polinomial (5.4). O autor afirma que, para (c) ímpar negativo, essa igualdade só ocorre em (c=-1). Isso é a prova geral publicada; os cálculos locais abaixo não a substituem.

Referência: R. A. Landvoy, DOI [10.1016/S0166-8641(97)00100-4](https://doi.org/10.1016/S0166-8641(97)00100-4), especialmente pp. 145–146.

## Cálculo independente em amostras

Foi generalizado o verificador do bracket de Kauffman e da normalização Jones para os membros com (c=-3,-5,-7,-9,-11). Para cada caso:
- entradas ((c,-2c-1,-2c+1));
- orientação admissível ((+1,-1,-1));
- writhe calculado por Landvoy: (w=3c);
- bracket calculado pela fórmula fechada de Díaz–Manchón;
- divisão exata pelo fator do unknot e normalização do writhe;
- comparação do polinômio completo com (1).

Todos os cinco exemplos têm Jones não trivial.

## Regularidade observada dos graus

Nas amostras calculadas, o span do Jones normalizado com (V_1(\bigcirc)=1) é:
[
operatorname{span}V_1=-4c-1.
]
A igualdade foi verificada para os cinco parâmetros selecionados. **Não é promovida a teorema geral nesta etapa**; para isso, é necessária dedução simbólica direta da fórmula de Landvoy ou uma demonstração independente.

## Exceção

Para (c=-1), a família dá (P(-1,1,3)), que Landvoy identifica como trivial. O verificador calcula (V_1(t)=1), como esperado.

## Estatuto

- **Teorema bibliográfico:** Alexander trivial e Jones não trivial para todo ímpar (c<-1).
- **Cálculo reproduzido:** cinco membros, Jones completo e writhe.
- **Padrão empírico:** span (-4c-1) nas cinco amostras.
- **Aberto:** provar simbolicamente a fórmula de span para todo (c) ímpar negativo menor que (-1).

Arquivos: `scripts/verify_landvoy_pretzel_family.py`, testes e workflow; diário em `diario_de_pesquisa/estudo-familia-pretzel-landvoy-2026-12-17.md`.
