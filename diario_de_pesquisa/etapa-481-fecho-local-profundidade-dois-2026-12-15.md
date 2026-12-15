# Etapa 481 — fecho local de reescritas em profundidade dois — 15/12/2026

## Pergunta

A ausência de melhoria observada na Etapa 480 persiste quando permitimos duas aplicações sucessivas das mesmas famílias de relações locais, em vez de apenas uma?

## Hipótese experimental

A vizinhança de profundidade dois pode alcançar grafias equivalentes que não aparecem diretamente em uma única aplicação de comutação distante, relação de Yang–Baxter de sinal puro ou inserção de par inverso adjacente. O teste não pressupõe que tais grafias melhorem o perfil.

## Método implementado

Para cada representante shortlex da bola de palavras de comprimento até quatro:
1. gerar os vizinhos exatos usando o gerador de reescritas da Etapa 480;
2. explorar por busca em largura até profundidade dois;
3. deduplicar palavras finais;
4. verificar novamente a igualdade da ação fiel de Artin entre cada palavra final e a raiz;
5. avaliar todos os cortes cíclicos com o cache exato da Etapa 480;
6. comparar o melhor perfil alcançado com o melhor perfil da raiz.

A execução foi limitada a dois e três fios, dividida em quatro shards por largura. A escolha reduz o custo inicial e permite medir a expansão combinatória antes de considerar quatro fios.

## Critérios de validação

- todos os oito trabalhos da matriz devem concluir;
- os quatro shards de cada largura devem cobrir a partição de representantes sem lacunas ou duplicações;
- os hashes SHA-256 das listas ordenadas de representantes devem coincidir com a recomputação independente;
- todos os endpoints devem preservar a ação de Artin da raiz;
- todos os cortes devem preservar exatamente o colchete do fecho;
- o certificado deve distinguir número de caminhos gerados de número de palavras finais distintas.

## Limitações

Profundidade dois não é o fecho transitivo das relações. A busca não resolve o problema da palavra ou da conjugação em geral, não inclui movimentos de Markov nem relações Yang–Baxter de sinais mistos e não permite conclusão de otimalidade global. Os resultados de dois e três fios não autorizam extrapolação automática para quatro ou mais fios.

## Implementação

- Script: `scripts/borromean_stage481_two_step_rewrite_closure.py`
- Workflow: `.github/workflows/borromean-stage481.yml`
- Branch experimental: `stage481-two-step-rewrite-closure`
- Base: branch homologada `stage480-four-strand-shards`
- Commits iniciais: `0c90f42fb3bb3012012fd2097fe2835293217a04` (script) e `70458a2c9fa03f0ab1e22c9acfb75df3a184cb4b` (workflow).

**Status:** implementação criada; aguardando execução e auditoria dos certificados. A etapa 481 não está homologada. A branch `main` permanece intocada.
