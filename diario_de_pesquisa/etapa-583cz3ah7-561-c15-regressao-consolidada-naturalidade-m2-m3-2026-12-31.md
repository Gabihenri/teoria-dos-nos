# AH.7.561-C15 — regressão consolidada da naturalidade

**Data:** 31/12/2026

## Objetivo

Reexecutar em uma única cadeia, sobre o estado atual do branch `main`, os testes de transporte M2–M3, naturalidade da aplicação estrutural, mudança de seção, mudança dos levantamentos dos geradores centrais e equivalência integral bidirecional.

## Cadeia de verificação

O script `verificadores/ah7561_c15_consolidated_naturality_regression.py` executa sequencialmente:

1. AH.553 — transporte exato dos parâmetros centrais admissíveis;
2. AH.554 — naturalidade de \(\varphi\), preservação do elemento de quadrado e compatibilidade da mudança de seção num conjunto simétrico finito;
3. AH.555 — covariância das mudanças de levantamento central, para os 16 vetores \(r_3\in(\mathbb Z/2)^4\);
4. AH.560 — equivalência integral bidirecional e transporte da base saturada.

## Interpretação

O teste finito de AH.554 é uma regressão computacional. A identidade universal de mudança de seção decorre algebricamente de o mapa \(F\) ser um isomorfismo de grupos e satisfazer \(F\varphi_3=\varphi_2F\); a execução não substitui essa justificação algébrica.

A etapa não demonstra que o ansatz de extensões centrais seja completo, não identifica todas as classes de \(H^2\), e não determina a classe de Whitehead.

## Homologação

**Pendente da CI AH.561.** A CI AH.560 também permanece pendente até confirmação de sua execução. Nenhuma homologação é declarada nesta etapa antes dos resultados do GitHub Actions.
