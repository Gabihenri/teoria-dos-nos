# Etapa 583-CZ.3-AH.7.20 — decomposição KL por classe exata e palavra D8

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Pergunta

Quais palavras canônicas D8 sustentam a contribuição KL de cada classe exata de isomorfismo? A análise separa a contribuição da classe exata (j) na palavra D8 (w), na holonomia (h), sem regressar a rankings de componentes individuais ou raízes DSU.

## Definição

AH.7.18 já fornece, para cada classe exata, holonomia e palavra D8, o termo agregado:
[
K_{jwh}=m_jsum_{cin j}kappa_{cwh},
]
em que os membros da classe têm a mesma matriz C8 30×2 e (m_j) é a multiplicidade. A contribuição total da classe é:
[
K_{jh}=sum_{w=1}^{30}K_{jwh}geq0.
]
A contribuição da palavra D8 é:
[
K_{wh}=sum_jK_{jwh},
quad
sum_wK_{wh}=I(W;Cmid H=h).
]
Para comparação global entre holonomias, usar (p(h)=N_h/sum_{h'}N_{h'}):
[
K_{jw}=sum_hp(h)K_{jwh},quad K_w=sum_hp(h)K_{wh}.
]
Não somar diretamente contribuições condicionais de holonomias sem essa ponderação.

## Relatórios

1. Matriz completa classe exata × 30 palavras D8 × 2 holonomias, incluindo zeros.
2. Para cada classe, ranking de palavras D8 por contribuição agregada e fração da contribuição KL da classe.
3. Para cada palavra D8, contribuição agregada sobre classes, participação em (I(W;Cmid H)), número de classes com contribuição positiva e ranking.
4. Comparação entre holonomias, grupos global/MI local positiva/complemento de MI local nula, mantendo os estratos separados.
5. Pares classe–palavra dominantes, com a distinção entre contribuição total da classe e contribuição por componente.
6. Verificação de consistência: soma por palavras recompõe cada classe; soma por classes recompõe cada palavra; soma de 30 palavras recompõe a MI condicional; ponderação entre holonomias recompõe o total global.

## Fontes fixas

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- AH.7.8: run 49905354852, artifact 17049086470, JSON SHA-256 `ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b`.
- AH.7.18: run 49912713256, artifact 17052996168, JSON SHA-256 `840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0`.
- AH.7.19: run 49913330765, artifact 17052701005, JSON SHA-256 `e8a6ee919a6bfa41c5ea337c1901a4f0f9a5667adbb2b01ff0488ee3a6c256ca`.

## Controles e limites

- Reconciliar cada classe e cada palavra D8 com AH.7.18 e AH.7.8, tolerância absoluta (10^{-12}) bits.
- Verificar 30 palavras em cada vetor, 25 classes com caminhos no universo global, 22 classes globais positivas, 12 no estrato MI local positiva e 10 no complemento.
- Testes sintéticos: uma classe sustentada por uma única palavra; duas classes compartilhando uma palavra; holonomia sem massa; ponderação por massas diferentes; termos célula-a-célula negativos cuja soma por classe continua KL não negativa.
- Os grupos são subconjuntos aninhados, não amostras independentes.
- Resultado é decomposição algébrica descritiva do censo finito. Não implica IID, significância, causalidade ou invariância topológica.


## Correção matemática incorporada à implementação

O termo agregado (K_{jwh}) para uma classe exata (j) e uma palavra D8 (w) pode ser negativo: é a soma, sobre componentes da classe, de contribuições célula-a-célula assinadas. A não negatividade KL vale para (K_{jh}=\sum_w K_{jwh}), não para cada parcela (K_{jwh}). Portanto, o relatório conserva os sinais e apresenta separadamente soma positiva, soma negativa e total líquido por classe. Não apresenta (K_{jwh}/K_{jh}) como participação percentual, pois a razão pode exceder 100% ou ser negativa devido ao cancelamento. Já a agregação sobre classes para cada palavra D8, (K_{wh}=\sum_jK_{jwh}), é a contribuição KL por linha e deve ser não negativa.


## Implementação e homologação final

**CI final:** [49914222969 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49914222969).  
**Artefato:** `17052946470`, `borromean-stage583cz3ah7-20-class-d8-kl-decomposition`.  
**SHA-256 ZIP:** `220a1fe162b5a612c7fb5b5815c14b1e460df67483ff2e0f5bd5f20a4e039625`.  
**SHA-256 JSON:** `22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8`.

Quatro testes sintéticos passaram. A CI baixou os quatro artefatos fixos, validou os hashes, reconciliou os vetores classe×D8 com AH.7.8 e AH.7.18, os totais por classe com AH.7.19 e a matriz bruta global 30×2 com AH.7.1. Tolerância absoluta: (10^{-12}) bits.

A primeira execução CI (49914050001) passou nos controles de soma, mas a inspeção mostrou que algumas parcelas (K_{jwh}) são negativas. O relatório foi corrigido para conservar os sinais, remover percentuais inválidos por classe e apresentar separadamente parcelas positivas e negativas. A execução final acima passou com essa correção.

## Resultado global — palavras D8

[
I(W;C\mid H)=0,24338958763745638\text{ bits}.
]

| Palavra D8 | Contribuição ponderada (bits) | Participação |
|---|---:|---:|
| `00000000` | 0,18618951969160370 | 76,4986% |
| `11111111` | 0,05487705024613625 | 22,5470% |
| `00110011` | 0,00174145140210084 | 0,7155% |
| `00101111` | 0,00013339008712906 | 0,0548% |
| `00011011` | 0,00010371663478946 | 0,0426% |

As duas palavras líderes somam aproximadamente **99,0456%** da informação condicional global. A contribuição agregada de cada palavra D8, após somar todas as classes, é não negativa e recompõe a MI.

### Comparação entre holonomias

- H={1,4}: `00000000` contribui 0,18540897829503570 bits (76,6017%); `11111111`, 0,05392498096190918 bits (22,2791%).
- H={2,3}: `00000000` contribui 0,18748720891301263 bits (76,3295%); `11111111`, 0,05645991318410273 bits (22,9859%).

A ordem das duas palavras principais é estável nas duas holonomias; a distribuição percentual difere modestamente.

### Estrato de MI local positiva

[
I(W;C\mid H, C\in G_+)=0,23858353043903358\text{ bits}.
]
As palavras `00000000` e `11111111` respondem por 76,7366% e 22,2943%, respectivamente. A estrutura dominante é praticamente a mesma do grupo global.

### Complemento de MI local nula

[
I(W;C\mid H, C\in G_0)=0,006208019795495438\text{ bits}.
]
Aqui o padrão muda: `00101101` contribui 0,005427728870914118 bits (87,4309%) e `00000000`, 0,000780290924581320 bits (12,5691%). A holonomia H={2,3} tem MI exatamente zero; a contribuição do estrato provém de H={1,4}.

## Quais classes sustentam as palavras dominantes?

- **CU-cohort-19** (35 componentes): contribuição líquida ponderada 0,08335872739682001 bits; sua parcela positiva é essencialmente `00000000` (0,08334781675906636 bits). Não apresenta parcela negativa.
- **Singleton P13**: contribuição líquida 0,05300502911057839 bits. A parcela positiva soma 0,07518820706035925 bits, liderada por `00000000` (0,07421002839529767); a parcela negativa soma −0,022183177949780863 bits, quase toda em `11111111`. Isso demonstra por que uma parcela classe–palavra pode superar 100% da contribuição líquida: existe cancelamento assinado.
- **CU-cohort-22** (35 componentes): contribuição líquida 0,01814537405987316 bits, com parcela positiva 0,018156569252405518 em `11111111` e pequena compensação negativa total de −0,000011195192532396.
- No grupo global, 8 das 22 classes têm ao menos uma parcela D8 negativa. Somando todas as classes, parcelas positivas = 0,27769841821770963 bits; parcelas negativas = −0,03430883058025322 bits; líquido = 0,24338958763745638 bits.

No complemento de MI local nula, a estrutura é mais simples: as classes com contribuição positiva estão concentradas em `00101101` ou `00000000`, sem parcelas D8 negativas nesse estrato.

## Conclusão AH.7.20

1. A MI global é quase inteiramente sustentada pelas duas palavras D8 extremas `00000000` e `11111111`.
2. O complemento de MI local nula tem assinatura distinta: `00101101` é responsável por 87,43% de sua MI.
3. A coorte repetida CU-cohort-19 contribui principalmente via `00000000`; a singleton P13 tem cancelamento entre uma parcela positiva forte em `00000000` e uma parcela negativa em `11111111`.
4. A não negatividade pertence à soma por classe (K_{jh}=\sum_wK_{jwh}) e à agregação por palavra (K_{wh}=\sum_jK_{jwh}), não a cada termo cruzado (K_{jwh}).

A interpretação permanece estritamente algébrica e descritiva do censo empírico finito. Não demonstra inferência IID, significância, causalidade ou invariância topológica.
