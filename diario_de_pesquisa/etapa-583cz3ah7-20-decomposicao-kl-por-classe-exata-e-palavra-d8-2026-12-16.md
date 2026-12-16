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
