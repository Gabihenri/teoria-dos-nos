# Etapa 583-CZ.3-AH.7 — análise descritiva global palavra–holonomia

**Data:** 16/12/2026  
**Estado:** análise descritiva do artefato AH.6 concluída; análise estratificada por componente pendente.

## Fonte e validação

- Reexecução reproduzível em CI: [workflow 49802505810](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49802505810), job `verify-ah7`, conclusão `success`; controles sintéticos, download do AH.6, análise do censo real e upload do relatório concluídos.
- Artefato de análise: ID `17002490006`, `borromean-stage583cz3ah7-global-analysis`; digest SHA-256 do ZIP: `8e7ee8b978cfe0fa8eac49afc753c41203179727ee60d2ccc7949246e9ee1a8b`.
- SHA-256 do JSON de análise: `d46ddd92647036af7b894c2b36e74703586f9949d10eb051a44dbaa4a2646cf4`.

- Entrada exclusiva: JSON do artefato AH.6, ID `16997193039`.
- SHA-256 do JSON: `53d6908fbbe200ec9f9cc4db8bc933a6ccd47e1d8153fd9eb1c7c3af14ce92a1`.
- O artefato AH.6 passou as verificações de integridade, divisibilidade por quatro, igualdade bruto/normalizado, marginais D8, marginais de holonomia e total AG.
- Total analisado: **157.435.838.818 ciclos C8**; matriz de 30 classes D8 × 2 classes de holonomia.

## Resultado global

| Medida | Resultado |
|---|---:|
| Ciclos na classe quadrática {1,4} | 98.306.121.241 (62,4420%) |
| Ciclos na classe não quadrática {2,3} | 59.129.717.577 (37,5580%) |
| Entropia de W (palavra D8) | 0,3767332109 bits |
| Entropia de H (holonomia) | 0,9548602459 bits |
| Entropia conjunta H(W,H) | 1,3314686339 bits |
| Informação mútua I(W;H) | **0,0001248229 bits** |
| I(W;H) / min(H(W), H(H)) | **0,0003313296** |

A informação mútua global é extremamente pequena em relação à entropia marginal da palavra: a associação agregada é muito próxima da independência, no sentido descritivo desta distribuição finita. Isso não é teste de significância nem inferência para uma população externa.

## Classes de palavra ocupadas

As 30 classes possíveis D8 foram preservadas; 16 têm contagem positiva e 14 são zeros estruturais no censo. A tabela abaixo mostra somente as classes ocupadas. As duas colunas de contagem são ciclos C8, não decomposições brutas.

| Palavra canônica | {1,4} | {2,3} | Total |
|---|---:|---:|---:|
| 00000000 | 6.411.901.287 | 4.118.913.859 | 10.530.815.146 |
| 00000111 | 443.483 | 260.049 | 703.532 |
| 00001001 | 4.228.812 | 956.056 | 5.184.868 |
| 00001011 | 5.940.715 | 2.603.392 | 8.544.107 |
| 00010011 | 434.128 | 147.972 | 582.100 |
| 00010111 | 4.632 | 2.635 | 7.267 |
| 00011011 | 6.070.648 | 3.537.556 | 9.608.204 |
| 00011111 | 631.795 | 433.882 | 1.065.677 |
| 00101011 | 59.935 | 12.863 | 72.798 |
| 00101101 | 1.362.996 | 172.164 | 1.535.160 |
| 00101111 | 10.149.563 | 3.835.014 | 13.984.577 |
| 00110011 | 135.700.325 | 52.618.576 | 188.318.901 |
| 00110111 | 5.359.881 | 2.216.672 | 7.576.553 |
| 01011011 | 48.991 | 17.314 | 66.305 |
| 01101111 | 42.233.546 | 12.332.311 | 54.565.857 |
| 11111111 | 91.681.550.504 | 54.931.657.262 | 146.613.207.766 |

## Leitura crítica

1. A classe `11111111` responde por **93,1257%** de todos os ciclos C8. Essa concentração domina a distribuição marginal de palavras e reduz fortemente a entropia de W.
2. As proporções condicionais da classe {1,4} variam entre as classes ocupadas; por exemplo, são aproximadamente 62,53% em `11111111`, 88,79% em `00101101` e 81,56% em `00001001`. As classes raras têm peso global muito pequeno, portanto diferenças condicionais locais não contradizem a informação mútua global reduzida.
3. O censo tem 35.294 componentes; 14.385 têm C8=0. Os quatro maiores concentram 40,60% dos ciclos e os dez maiores, 43,64%. A distribuição é fortemente heterogênea.
4. O JSON AH.6 não contém `joint_by_component_cycles`. Assim, não é possível calcular MI por componente nem leave-one-component-out para a associação palavra–holonomia. Não substituir essa informação por concentração do C8 total: são grandezas diferentes.
5. Não usar testes IID sobre os 157 bilhões de ciclos. Componentes e subestruturas da matriz são as unidades de dependência; mesmo a análise por componente exigirá interpretação descritiva cuidadosa.

## Conclusão limitada

No censo finito da matriz rotulada, a distribuição conjunta palavra D8–holonomia apresenta informação mútua positiva, mas numericamente muito pequena (aprox. 1,248×10⁻⁴ bits). A associação agregada é, portanto, muito fraca em termos de informação mútua, apesar de algumas proporções condicionais diferirem nas classes raras. A concentração de ciclos em poucos componentes e na classe de palavra `11111111` impede uma leitura simplista do escalar global.

As palavras L/R dependem da apresentação e da rotulação da matriz. Nenhum resultado desta etapa demonstra invariância topológica, causalidade ou propriedade intrínseca do enlace de Borromeu.

## Próxima etapa proposta — AH.7.1

Estender o censo AH.6 para preservar, por componente, as matrizes conjuntas 30×2 (ou uma representação esparsa exatamente equivalente), reconciliando sua soma com a matriz global. Em seguida:
- calcular distribuição de I(W;H) entre componentes não vazios;
- calcular leave-one-component-out e leave-top-k-out;
- verificar se o pequeno valor global decorre de associação fraca em quase todos os componentes ou de cancelamento/heterogeneidade entre componentes;
- manter os mesmos totais, marginais, checksums e oráculos diretos.

**Autoria:** Leandro Sabino dos Santos.
