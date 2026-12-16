# Etapa 583-CZ.3-AH.7.4 — decomposição aditiva da MI por classe D8

**Data:** 16/12/2026  
**Estado:** protocolo e implementação preparados; CI e resultados homologados pendentes.

## Pergunta

Quais classes D8 respondem pela informação mútua dentro de cada grupo da partição AH.7.3? Em particular, qual classe explica a MI elevada do pequeno complemento (componentes com MI local nula)?

## Método

Para cada matriz de grupo 30×2, usar a decomposição exata:
I(W;H) = soma_w P(W=w) D_KL(P(H|W=w) || P(H)).
O termo por linha é não negativo e os 30 termos somam a MI do grupo, salvo tolerância numérica de 10^-12 bits. Recalcular para grupo de MI local positiva, complemento e matriz global.

## Verificações

- Reutilizar o censo AH.7.1 fixado no run 49803451685/artifact 17008002286.
- Reconstruir a partição por MI local > 10^-15 bits e reconciliar todas as 60 células.
- Validar as 30 linhas D8 contra o histograma de proveniência.
- Exigir soma dos 30 termos de KL igual à MI recalculada de cada grupo.
- Não interpretar as MIs dos grupos como aditivas entre si; apenas a decomposição por linhas dentro de cada grupo é aditiva.

## Arquivos

- scripts/analyze_stage583cz3ah7_4_d8_mi_decomposition.py
- scripts/tests/test_stage583cz3ah7_4_d8_mi_decomposition.py
- .github/workflows/verify-stage583cz3ah7-4.yml

## Limites

Resultado descritivo da matriz rotulada finita. Sem IID, p-valores, causalidade ou reivindicação de invariância topológica.
\n\n## Resultado homologado\n\n- CI principal: [run 49903037925](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49903037925), success; controles sintéticos, download do insumo, análise e upload aprovados. Execução paralela 49903005603 também produziu artefato válido.\n- Artefato de referência `17046939396`, digest SHA-256 do ZIP `025b30716a86aaa21f6f0fa7f4ee75d4df60bb453e29af1cb8b1a3245bc4bbdf`.\n- SHA-256 do JSON interno `eb3940e3a137c59fd5f29b0bb5c5c2a0542da8a9818c8772c8d9683217f1369f`, conferido contra o manifesto `.sha256`.\n- Grupo complementar: MI `0,0004444944605481783` bits; a classe D8 `00101101` contribui `0,00044433241944628546` bits, ou `99,96354485%` da MI do complemento. A classe `00000000` contribui os `0,03645515%` restantes.\n- Grupo de componentes com MI local positiva: MI `0,00011844315156073491` bits; principais contribuições por classe: `00000000` (37,0086%), `00110011` (29,9701%) e `01101111` (21,7138%).\n- Matriz global: MI `0,0001248228637158949` bits; as três classes principais são `00000000` (39,6443%), `00110011` (28,4445%) e `01101111` (20,5966%).\n- Os 30 termos de KL por classe somam a MI de cada grupo dentro da tolerância de 10^-12 bits. Esta decomposição por linhas é aditiva dentro de cada matriz; as MIs entre grupos continuam não aditivas.\n