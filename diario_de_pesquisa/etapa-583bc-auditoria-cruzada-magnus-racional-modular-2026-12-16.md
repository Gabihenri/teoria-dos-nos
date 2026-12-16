# Etapa 583-BC — auditoria cruzada racional e modular do completamento de Magnus em grau sete

**Data:** 16/12/2026  
**HEAD de código auditado:** `8b4ec45820061adb1b64295f0538ad0d84186a85`  
**Execução homologada:** [CI 49694828407](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49694828407), sucesso.  
**Artefato:** `borromean-stage583bc-exact-modular-crossaudit`, ID `16952920793`, SHA-256 ZIP `739df3b0a8b3c513b5c359c188644010271f220e2c0cc76b6df96b184858bdf3`.

## Motivação

A Etapa 203 já registrava a classificação racional e integral da sétima camada, mas sua própria errata dizia que o script havia sido corrigido depois de um erro de execução e que os resultados aguardavam reprodução independente. A Etapa 583-BB, por sua vez, obteve posto 1.054 em seis corpos finitos.

Esta etapa executa novamente a rotina racional exata da Etapa 203 e compara seus resultados com uma segunda implementação esparsa modular, usada na Etapa 583-BB. A finalidade é fechar a lacuna de reprodutibilidade indicada na errata e conferir que a apresentação e o domínio dos cálculos coincidem.

## Procedimento

1. Executar `scripts/borromean_g7_filtered_completion.py`, que usa coeficientes racionais exatos para os postos, coordenadas de Lie e matriz integral de levantamentos, incluindo forma normal de Smith.
2. Importar a implementação modular esparsa de `scripts/borromean_stage583bb_magnus_bilateral_ideal_degree7.py` e reconstruir o ideal bilateral completo em (mathbb F_p), para (p=2,3,5,7,11,13).
3. Em cada corpo, testar os três alvos de `stage583ae_targets.txt).
4. Exigir igualdade do posto modular com o posto racional e pertinência dos três alvos nas seis especializações.
5. Gerar certificado JSON, baixar o artefato da CI e validar o JSON e o SHA-256 do ZIP.

As duas rotas usam aritmética e rotinas de eliminação diferentes: racional exata com `Fraction`/SymPy e modular esparsa sobre corpos finitos.

## Resultados racionais reproduzidos

| Quantidade | Resultado |
|---|---:|
| Multiplicadores bilaterais | 1.641 |
| Posto das restrições até grau seis | 280 |
| Posto do ideal truncado até grau sete | 1.054 |
| Espaço associativo inicial em grau sete | 774 |
| Dimensão de (L_7(3)) | 312 |
| Posto da soma com o espaço de Lie | 936 |
| Interseção com (L_7(3)) | 150 |
| Levantamentos concretos no fecho normal | 216 |
| Posto da matriz integral dos levantamentos | 150 |
| Fatores invariantes não nulos de Smith | 150 unidades |
| Posto livre do quociente racional da camada | 162 |

O script verificou individualmente os 216 levantamentos: todos têm termos inferiores a grau sete nulos e termo homogêneo de grau sete igual ao colchete de Lie esperado. A forma normal de Smith da matriz (312\times216) tem 150 fatores invariantes não nulos, todos iguais a 1. Assim, a rede gerada pelos levantamentos é primitiva.

A combinação dos dados racionais e da primitividade reproduz o resultado registrado na Etapa 203:
[
G_7/G_8\cong\mathbb Z^{162},
]
no contexto da apresentação de Wirtinger fixada no estudo.

## Conferência modular dos mesmos relatores e alvos

| Corpo | Posto do ideal | Alvo 0 | Alvo 1 | Alvo 2 |
|---|---:|---|---|---|
| (mathbb F_2) | 1.054 | pertence | pertence | pertence |
| (mathbb F_3) | 1.054 | pertence | pertence | pertence |
| (mathbb F_5) | 1.054 | pertence | pertence | pertence |
| (mathbb F_7) | 1.054 | pertence | pertence | pertence |
| (mathbb F_{11}) | 1.054 | pertence | pertence | pertence |
| (mathbb F_{13}) | 1.054 | pertence | pertence | pertence |

Os seis postos modulares coincidem com o posto racional 1.054. Todos os três alvos continuam pertencendo ao ideal bilateral truncado em cada corpo.

## Conclusão

A reexecução exata reproduziu os resultados racionais e integrais anteriormente relatados para grau sete, e a segunda implementação modular coincidiu com o posto racional em seis corpos. A lacuna de reprodutibilidade assinalada na errata da Etapa 203 fica atendida pela execução atual do script corrigido, acompanhada da comparação modular.

Isso fortalece a confiança nos cálculos estruturais da sétima camada. Não muda, contudo, o resultado da busca de obstrução dos três alvos: eles sobrevivem ao ideal bilateral truncado até grau sete. Sua pertinência ao fecho normal completo permanece em aberto.

A classificação (G_7/G_8\cong\mathbb Z^{162}) é uma afirmação sobre a sétima camada inferior-central do grupo dos anéis borromeanos, não sobre a pertinência dos três alvos ao fecho normal completo, nem sobre preservação periférica ou realização geométrica de mapas candidatos.

## Reprodutibilidade e correção operacional

- Auditor cruzado: `scripts/borromean_stage583bc_exact_modular_crossaudit.py`.
- Rotina racional exata: `scripts/borromean_g7_filtered_completion.py`.
- Rotina modular: `scripts/borromean_stage583bb_magnus_bilateral_ideal_degree7.py`.
- Workflow: `.github/workflows/borromean-stage583bc-exact-modular-crossaudit.yml`.
- CI: run 49694828407, concluída com sucesso.
- Artefato JSON: `certificados/borromean_stage583bc_exact_modular_crossaudit.json`, dentro do artefato 16952920793.

Uma primeira execução da auditoria publicou um JSON com dois caracteres literais extras no final do arquivo, embora os cálculos tivessem terminado. O artefato dessa tentativa foi descartado como certificado inválido. O escritor foi corrigido, a CI foi executada novamente e o artefato final foi baixado e analisado com um parser JSON estrito. O ZIP final tem o SHA-256 informado no cabeçalho; o JSON interno é válido.

## Próxima direção

Não é produtivo aumentar automaticamente o grau de Magnus. A próxima investigação deve voltar à pergunta de pertinência dos alvos e procurar um quociente ou módulo com informação que não seja absorvida pelo ideal bilateral truncado, preservando o controle de apresentação e marcação periférica.
