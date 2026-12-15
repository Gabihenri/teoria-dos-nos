# Etapa 402 — Quocientes nilpotentes de classe 2 — 15/12/2026

## Objetivo

Comparar os quocientes de classe 2 das duas apresentações de três geradores:
- apresentação semissimplicial reduzida, com dois relatores;
- apresentação candidata do fecho da trança, com três relatores transportados provisoriamente para a base \((g_{665},g_{68},g_{668})\).

## Convenção e forma normal

Usamos
\[
[x_i,x_j]=x_i^{-1}x_j^{-1}x_ix_j,\quad i<j,
\]
e a forma normal
\[
x_1^{a_1}x_2^{a_2}x_3^{a_3}
[x_1,x_2]^u[x_1,x_3]^v[x_2,x_3]^w.
\]
A coleta foi implementada por aritmética inteira exata. O script contém testes de sanidade: \([x_1,x_2]\) tem coordenada \((1,0,0)\), enquanto um comutador de peso 3 tem coordenadas de peso 2 nulas.

## Resultado

Em todos os relatores das duas apresentações:
- as três somas de expoentes são zero;
- as três coordenadas de comutadores básicos de peso 2 também são zero.

Portanto, cada relator pertence a \(\gamma_3(F_3)\). Consequentemente, ao quocientar qualquer uma das apresentações por seu subgrupo de comutadores de peso 3, os relatores desaparecem e obtemos
\[
G/\gamma_3(G)\cong F_3/\gamma_3(F_3)=N_{3,2}.
\]
O subgrupo comutador de \(N_{3,2}\) é livre abeliano de posto 3, com base representada por \([x_1,x_2],[x_1,x_3],[x_2,x_3]\). Assim, ambos os quocientes de classe 2 coincidem com o grupo nilpotente livre de classe 2 e posto 3.

## Interpretação

Este invariante também não distingue as apresentações. O resultado localiza a primeira possível diferença nilpotente na classe 3 ou superior. Não prova isomorfismo dos grupos originais nem igualdade dos fechos normais.

A marcação da apresentação candidata permanece provisória; a conclusão é relativa ao transporte registrado no script.

## Próxima etapa

Calcular o quociente de classe 3, onde os relatores podem deixar de desaparecer. Usar coleta exata em base de Hall ou uma implementação independente de Magnus truncada até grau 3, com convenções e testes cruzados explícitos.

## Reprodutibilidade

- Script: `scripts/borromean_stage402_class2_nilpotent_quotients.py`.
- Certificado: `certificados/borromean_stage402_class2_nilpotent_quotients.json`.
- Workflow: `.github/workflows/borromean-stage402.yml`.

**Classificação:** resultado exato; ambos os quocientes de classe 2 são \(N_{3,2}\); nenhuma conclusão sobre classe 3 ou os grupos completos.
