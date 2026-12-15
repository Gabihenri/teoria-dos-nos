# Etapa 395 — Transporte C₃ dos espaços de discrepância em grau seis — 15/12/2026

## Objetivo

Testar se a ação cíclica marcada
\[
\sigma(m_1)=m_2,\quad \sigma(m_2)=m_3,\quad \sigma(m_3)=m_1
\]
transporta diretamente o espaço de discrepâncias homogêneas de grau seis associado ao par \((R_i,r_i^{-1})\) para o espaço correspondente ao par seguinte.

A comparação é deliberadamente mais forte que comparar os 27 representantes coluna a coluna: comparamos os subespaços completos, usando postos racionais exatos.

## Método

Recalculamos, a partir das apresentações certificadas nas Etapas 329 e 373, as 27 diferenças de grau seis de cada par de relatores, conforme a construção da Etapa 394. Em seguida aplicamos a permutação de letras induzida por \(\sigma\) a cada vetor homogêneo e comparamos:

- posto do espaço transportado;
- posto do espaço-alvo;
- posto da soma dos dois espaços;
- dimensão da interseção, calculada por
\[
\dim(U\cap V)=\dim U+\dim V-\dim(U+V).
\]

Também calculamos o posto conjunto das 81 colunas dos três pares.

## Resultados exatos

| Transporte | Posto origem | Posto alvo | Posto da soma | Interseção |
|---|---:|---:|---:|---:|
| 1 → 2 | 27 | 27 | 54 | 0 |
| 2 → 3 | 27 | 27 | 54 | 0 |
| 3 → 1 | 27 | 27 | 54 | 0 |

Em cada transporte, os dois espaços têm dimensão 27 e interseção trivial. Portanto, **não são iguais** sob a permutação literal dos geradores no espaço tensorial homogêneo livre de grau seis.

Além disso, o posto conjunto das 81 colunas dos três pares é 81. Logo, as três famílias de 27 vetores são conjuntamente linearmente independentes nesse espaço homogêneo.

O número de colunas individuais transportadas exatamente para a coluna indexada correspondente também foi zero nos três casos. Essa observação é secundária: a conclusão principal vem da interseção nula entre os espaços completos.

## Interpretação e limite lógico

Este resultado **não demonstra quebra da simetria geométrica C₃** nem diferença entre os grupos. Ele demonstra uma obstrução mais específica: a ação de permutação livre \(m_1\mapsto m_2\mapsto m_3\mapsto m_1\), aplicada sem os conjugadores que acompanham as imagens dos relatores, não transporta os espaços de discrepância da maneira direta.

A Etapa 394 já advertia que as imagens dos relatores sob a ação marcada podem ser conjugadas, e não literalmente iguais aos relatores seguintes. A comparação correta no nível de ideais bilaterais deve incluir esses conjugadores e a ação induzida sobre os multiplicadores à esquerda e à direita. A comparação no quociente Borromeano exige ainda reduzir módulo das relações apropriadas.

Portanto, a leitura correta é:
1. os três espaços de discrepância têm dimensão 27;
2. são conjuntamente independentes no espaço livre homogêneo de grau seis;
3. a permutação literal de letras os leva a espaços disjuntos, não aos espaços seguintes;
4. a equivariância marcada com conjugação continua em aberto.

## Próxima tarefa

Determinar, por cálculo em palavras livres, as identidades de conjugação para \(\sigma(R_i)\) e para \(\sigma(r_i)\). Em seguida, transportar as diferenças incluindo os conjugadores, as ações nos multiplicadores e a redução no quociente. Não substituir esse trabalho por uma simples permutação de índices.

## Reprodutibilidade

- Script: `scripts/borromean_stage395_c3_discrepancy_transport.py`.
- Certificado: `certificados/borromean_stage395_c3_discrepancy_transport.json`.
- Workflow: `.github/workflows/borromean-stage395.yml`.
- CI: execução [49514596336](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49514596336) concluída com `success`.

**Classificação:** resultado exato de álgebra linear racional no espaço homogêneo livre de grau seis; obstrução à permutação literal, sem conclusão sobre simetria geométrica, isomorfismo de grupos ou equivalência periférica.
