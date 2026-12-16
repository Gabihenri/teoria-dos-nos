# Etapa 583-BU — teste de levantamento simultâneo dos complementos sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BT, commit f48052cc41c47565997eb629369d8d7e07c48235.  
**Estado:** homologada; workflow específico aprovado.

## 1. Pergunta e critério

Os blocos não adjacentes encontrados em 583-BT dependem da escolha dos representantes dos quocientes G_ij? Um representante v em C_ij pode ser substituído por v+w, com w no denominador D_ij=F_(i+1,j)+F_(i,j+1), sem alterar sua classe em G_ij. Testamos se tal correção pode remover simultaneamente as componentes não adjacentes de x(v) e y(v), mantendo congelados os complementos-alvo da etapa BT.

Para cada célula, constrói-se a aplicação linear de obstrução que envia w em D_ij para as coordenadas proibidas do par (x(w),y(w)): todas as coordenadas fora de C_(i+1,j) na primeira componente e fora de C_(i,j+1) na segunda. Para cada vetor da base de origem, testa-se se o vetor oposto às suas obstruções pertence à imagem dessa aplicação. A pertença equivale à existência de uma correção para aquele vetor, simultaneamente para x e y, relativamente à decomposição-alvo fixa.

## 2. Resultados certificados

- Dimensão da base global: 1.579.
- Vetores individualmente levantáveis: **1.508**.
- Vetores com obstrução para o alvo congelado: **71**.
- Células com vetores obstruídos: (0,0): 5; (0,1): 12; (0,2): 12; (1,0): 14; (2,0): 14; (3,0): 14.
- Nas outras 19 células, todos os vetores selecionados passaram o teste individual.

A matriz das dimensões das imagens das aplicações de correção é:

```text
1418 1070  767 464 174
1074  812  580 348 116
 769  580  406 232  58
 464  348  232 116   0
 174  116   58   0   0
```

Os números acima são postos das imagens de correção no espaço de obstruções emparelhadas, não dimensões de submódulos. O certificado registra também os índices globais dos 71 vetores que não admitem correção individual com o alvo fixo.

## 3. Interpretação e limites

Para 71 vetores da base específica de 583-BS, não existe correção individual w em D_ij que faça simultaneamente x(v+w) e y(v+w) ficarem apenas nos complementos-alvo imediatos congelados. Isso mostra que os blocos não adjacentes não podem ser removidos por uma simples troca independente de representante desses vetores mantendo fixa a decomposição-alvo usada no teste.

Não é uma obstrução independente da base: misturas lineares dentro dos complementos e uma alteração simultânea dos complementos-alvo ainda não foram testadas. Portanto, não concluímos que toda escolha global de complementos tenha necessariamente blocos não adjacentes.

## 4. Reprodutibilidade

- Script: scripts/borromean_stage583bu_gauge_lift_f5.py.
- Workflow: .github/workflows/borromean-stage583bu-gauge-lift-f5.yml.
- CI específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49705253272, aprovada.
- Artefato: borromean-stage583bu-gauge-lift-f5 (ID 16957555378).
- SHA-256 da entrada: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
