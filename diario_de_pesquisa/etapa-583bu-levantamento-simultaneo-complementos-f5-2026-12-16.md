# Etapa 583-BU — teste de levantamento simultâneo dos complementos sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BT, commit f48052cc41c47565997eb629369d8d7e07c48235.  
**Estado:** implementação publicada; aguardando CI.

## 1. Pergunta

Os blocos não adjacentes encontrados em 583-BT dependem da escolha dos representantes dos quocientes G_ij? Um representante v em C_ij pode ser substituído por v+w, com w no denominador D_ij=F_(i+1,j)+F_(i,j+1), sem alterar sua classe em G_ij. Esta etapa testa se tal correção pode remover simultaneamente as componentes não adjacentes de x(v) e y(v), mantendo congelados os complementos-alvo da etapa BT.

## 2. Critério linear

Para cada célula, constrói-se a aplicação linear de obstrução que envia w em D_ij para as coordenadas proibidas do par (x(w),y(w)), isto é, todas as coordenadas fora de C_(i+1,j) na primeira componente e fora de C_(i,j+1) na segunda. Para cada vetor de base v do complemento de origem, testa-se se o vetor oposto às suas obstruções pertence à imagem dessa aplicação.

A pertença é equivalente à existência de uma correção w para aquele vetor, simultaneamente para x e y, relativamente à decomposição-alvo fixa. O posto da imagem e a quantidade de vetores levantáveis são calculados por eliminação esparsa exata em F5.

## 3. Limite lógico

Este é um teste individual de levantamento com decomposição-alvo congelada. Mesmo que todos os vetores sejam individualmente levantáveis, isso não constrói automaticamente uma escolha global compatível de complementos, porque as correções escolhidas em uma célula também alteram a decomposição-alvo usada em células vizinhas. Se houver obstrução, ela prova que a correção é impossível para aquele vetor sob o alvo congelado.

## 4. Resultados

Os postos das aplicações de obstrução e as contagens de vetores levantáveis serão preenchidos após a execução do certificado.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bu_gauge_lift_f5.py.
- Workflow: .github/workflows/borromean-stage583bu-gauge-lift-f5.yml.
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
