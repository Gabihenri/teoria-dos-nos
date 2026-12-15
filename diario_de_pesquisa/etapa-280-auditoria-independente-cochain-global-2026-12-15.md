# Etapa 280 — Auditoria independente da cochain global — 15/12/2026

## 1. Objetivo

Auditar o certificado integral da Etapa 279 sem confiar apenas no solver nem no sistema reduzido exportado. A auditoria reconstrói o quociente semissimplicial, recupera os 800 geradores de arestas, recompõe a cochain integral completa e recalcula diretamente o cobordo em todas as 1.248 faces.

## 2. Procedimento independente

O script \`scripts/borromean_audit_global_extension.py\`:
1. reconstrói o modelo semissimplicial canônico e suas matrizes de fronteira;
2. importa os 216 valores de fronteira e os 584 valores livres do certificado persistido;
3. verifica que os conjuntos de arestas são disjuntos e cobrem exatamente os 800 geradores;
4. recalcula a cochain periférica por último vértice e compara os 216 valores termo a termo;
5. calcula diretamente, para cada 2-simplexo \(\sigma\),
   \[
   (\delta U)(\sigma)=\sum_{e\subset\partial\sigma}[\sigma:e]U(e).
   \]

A auditoria não usa o vetor residual fornecido pelo solver; reconstrói a matriz de cobordo a partir das incidências semissimpliciais originais.

## 3. Resultado

O GitHub Actions terminou com sucesso e reportou:
- cochain global reconstruída: 800 coeficientes inteiros;
- valores da fronteira comparados literalmente com \(U_\mu\): 216;
- equações de cociclo recalculadas independentemente: 1.248;
- resíduo absoluto máximo: 0;
- auditoria da cochain global integral: PASS.

Portanto:
\[
\boxed{\delta U=0\quad\text{e}\quad i_s^*U=U_\mu}
\]
são agora verificados no modelo semissimplicial completo por reconstrução independente do certificado.

## 4. Arquivos

- \`scripts/borromean_audit_global_extension.py\`: auditor independente.
- \`scripts/borromean_global_extension_system.py\`: montagem do sistema.
- \`scripts/borromean_solve_global_extension.py\`: solver exato.
- \`certificados/borromean_global_extension_solution.json\`: os 216 valores de fronteira e 584 valores livres.
- Workflow \`.github/workflows/python-tests.yml\`: inclui a cadeia de verificações.

## 5. Classificação

**Resultado demonstrado e verificado computacionalmente de forma independente:** a cochain integral global \(U\) existe no modelo compacto semissimplicial, satisfaz \(\delta U=0\) em todas as faces e restringe literalmente ao cociclo periférico meridiano \(U_\mu\).

A identificação da cúspide strand com um dos índices \(m_i\) da apresentação de Wirtinger continua pendente. Também não foi construída ainda a comparação explícita de cochains entre o complexo semissimplicial e a resolução de Fox.

## 6. Próxima etapa — Etapa 281

Construir um mapa de comparação cochain entre o modelo semissimplicial compacto e a resolução de Fox/Wirtinger. O alvo imediato é transportar a cochain global \(U\) e comparar seus períodos e valores meridianos, sem presumir previamente qual rótulo \(m_i\) corresponde à cúspide strand.
