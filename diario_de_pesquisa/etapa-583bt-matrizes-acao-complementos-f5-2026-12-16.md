# Etapa 583-BT — matrizes de ação nos complementos bifiltrados sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BS, commit 294e9fd7aa5d62e97b7c754997bc729b9e4179ad.  
**Estado:** implementação publicada; aguardando CI.

## Objetivo

Usar a base vetorial global certificada em 583-BS para calcular as matrizes de x e y em blocos indexados pelos 25 complementos C_ij. A questão é determinar como os operadores conectam os complementos escolhidos, sem supor que sejam submódulos.

## Método

O script reconstrói os complementos de modo determinístico, monta uma eliminação esparsa com coordenadas na base global e resolve exatamente as coordenadas de x(v) e y(v) para cada vetor da base. Para cada par de células, calcula o posto do bloco correspondente da matriz.

São testadas as contenções esperadas x(C_ij) contido em F_(i+1,j) e y(C_ij) contido em F_(i,j+1), equivalentes a suporte apenas em células-alvo (k,l) com k maior ou igual a i+1, l maior ou igual a j para x; e k maior ou igual a i, l maior ou igual a j+1 para y.

## Resultados

As matrizes de blocos, seus postos e os testes de suporte serão registrados a partir do certificado da CI. Não se antecipa uma conclusão sobre estabilidade dos complementos ou decomposição em módulos.

## Reprodutibilidade

- Script: scripts/borromean_stage583bt_block_action_f5.py.
- Workflow: .github/workflows/borromean-stage583bt-block-action-f5.yml.
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
