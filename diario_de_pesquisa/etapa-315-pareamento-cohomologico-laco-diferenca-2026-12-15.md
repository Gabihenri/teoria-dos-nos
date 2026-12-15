# Etapa 315 — Pareamento cohomológico do laço de diferença — 15/12/2026

## Objetivo

Testar se a palavra de diferença da Etapa 314 é detectada em homologia. Em vez de interpretar a redução livre como prova de não trivialidade, avaliamos o ciclo geométrico correspondente por um cociclo integral global já certificado na Etapa 279.

## Método

1. Reconstruir a cochain integral global (U\in C^1_{ss}(M;\mathbb Z)) a partir de `certificados/borromean_global_extension_solution.json`.
2. Recomputar independentemente `\delta U=0` nas 1.248 faces do núcleo semissimplicial.
3. Construir as cadeias orientadas dos dois caminhos baricêntricos da Etapa 314.
4. Verificar que ambos têm a mesma fronteira e que a diferença é um 1-ciclo.
5. Avaliar \\(U\\) nos dois caminhos e no ciclo de diferença.

## Resultado computacional

- Valores da cochain global reconstruídos: 800.
- Equações de cociclo verificadas: 1.248; todos os resíduos são zero.
- Caminho direto: (0\to3), com 3 arestas baricêntricas.
- Caminho alternativo: (0\to1\to2\to3), com 7 arestas baricêntricas.
- Avaliação no caminho direto: \\(U(p_d)=1\\).
- Avaliação no caminho alternativo: \\(U(p_a)=1\\).
- Avaliação no laço de diferença:
  [
  \langle U,p_d-p_a\rangle=1-1=0.
  ]
- A diferença é um ciclo fechado: verificado.

## Interpretação matemática

O cociclo escolhido não distingue os dois caminhos: ambos têm o mesmo valor cohomológico. Portanto, essa classe específica não detecta o laço de diferença.

**Isso não prova que o laço seja nulo em \\(H_1\\), muito menos que seja nulo-homotópico em \\(\\pi_1\\).** Para decidir a classe homológica seria necessário avaliar uma base completa de (H^1(M;\mathbb Z)). Para decidir a trivialidade no grupo fundamental, ainda seria necessária uma análise não abeliana da apresentação com 673 geradores e 1.248 relatores, ou uma simplificação certificada equivalente.

A correspondência marcada entre a cúspide strand e um meridiano \\(m_i\\) de Wirtinger também continua em aberto.

## Certificado e verificação

Certificado: `certificados/borromean_stage315_difference_loop_homology.json`.

Verificador: `scripts/borromean_semisimplicial_dual_path_homology.py`.

O script foi incluído no workflow principal em `.github/workflows/python-tests.yml`. A execução [49479285412](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49479285412) terminou com sucesso, incluindo a execução do verificador da Etapa 315.

## Conclusão e classificação

**Resultado computacional certificado:** a diferença dos caminhos é um ciclo fechado e tem pareamento zero com o cociclo global \\(U\\) da Etapa 279.

**Não demonstrado:** trivialidade ou não trivialidade da classe em \\(H_1\\), trivialidade em \\(\\pi_1\\), equivalência marcada com a apresentação de Wirtinger.

## Próxima etapa

Etapa 316: calcular a classe homológica completa do ciclo de diferença, construindo uma base integral de \\(H^1\\) do núcleo e avaliando todos os cociclos independentes. Se a classe for não nula, isso prova não trivialidade em \\(\\pi_1\\); se for nula, a investigação deve seguir no nível não abeliano, sem concluir nulidade homotópica.
