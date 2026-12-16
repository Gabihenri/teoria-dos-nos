# Etapa 583-CZ.3-AH.7.8 — contribuições KL por classe D8 e holonomia

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.7 mostrou que, no complemento de MI local nula, I(W;C|H={2,3})=0 porque todos os 357.076.620 registros desse estrato estão na classe D8 `00000000`, embora distribuídos por 45 componentes. Já H={1,4} contém duas classes D8 no complemento e sustenta integralmente I(W;C|H)=0,006208019795 bits. A próxima pergunta é identificar quais classes D8 produzem as contribuições positivas e negativas que se somam à MI condicional em cada holonomia.

## Cálculo

Para cada grupo (global, MI local positiva e complemento) e cada holonomia h, construir a matriz de contagens n(w,c|h). Decompor a informação mútua em contribuições por classe D8:

K_w(h) = Σ_c p(w,c|h) log₂[n(w,c,h) N_h / (n(w,h)n(c,h))].

A soma em w deve reproduzir I(W;C|H=h). As contribuições individuais podem ser negativas; não devem ser truncadas nem interpretadas isoladamente como probabilidades. Reportar por classe D8: contagem, massa condicional, número de componentes com presença, K_w(h), participação no total condicional quando o denominador não for zero. Reportar também as classes ordenadas por contribuição positiva, negativa e valor absoluto.

## Controles

- Reutilizar o censo AH.7.1 fixado (run 49803451685, artifact 17008002286).
- Reconciliar as 60 células globais e reproduzir os resultados AH.7.6/AH.7.7 para cada grupo.
- Exigir soma de K_w(h) igual a I(W;C|H=h) com resíduo absoluto inferior a 10^-12 bits.
- Incluir teste sintético com contribuição negativa de uma linha e MI total não negativa.
- Incluir teste para holonomia ausente, sem divisão por zero.
- Preservar classes com contagem zero fora das tabelas de suporte; não atribuir contribuição artificial.

## Questão descritiva específica

No complemento AH.7.5, verificar numericamente se a classe `00101101` produz a contribuição dominante em H={1,4}, enquanto `00000000` compensa parcialmente essa contribuição; confirmar que H={2,3}, com apenas `00000000`, tem K_w=0. A hipótese é baseada nas assinaturas de suporte já homologadas, mas os valores KL devem ser calculados e auditados nesta etapa.

## Limites

Contribuições KL são uma decomposição algébrica da MI condicional na distribuição empírica finita ponderada pelas decomposições brutas. Valores negativos são admissíveis. Não inferir causalidade, mecanismo topológico, independência IID ou invariância do enlace.


## Correção conceitual incorporada durante a auditoria

A especificação inicial dizia que as contribuições agregadas por classe D8 poderiam ser negativas. Isso é matematicamente incorreto para a agregação por W: para cada classe w,

K_w(h) = p(w|h) D_KL(P(C|W=w,H=h) || P(C|H=h)) ≥ 0.

Logo, cada contribuição agregada por D8 é não negativa. Os termos assinados são as contribuições célula a célula (w,c), e podem ser negativos; sua soma sobre c para uma classe w é a KL não negativa acima. A implementação foi corrigida para reportar, para cada D8, a contribuição agregada não negativa e também os totais de células positivas/negativas e suas somas assinadas. O teste sintético agora verifica explicitamente uma célula negativa compensada por outra positiva, sem exigir uma contribuição D8 negativa. Essa correção substitui a exigência inicial impossível.


## Resultados numéricos da análise AH.7.8

A execução analítica completa passou na CI [49905160022](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49905160022), com os quatro controles sintéticos, download do censo fixo AH.7.1, reconciliação e publicação do artefato `17050180869`. O ZIP tem SHA-256 `dd08e0bd721d2156419ecea58f30c487471eb627598e52b7e212d90ec3b44ba4`; JSON `42407b01eac3acd8d10c9dc0032ad308f29c6742047e5890ede06d5fa2133294`, conferido com o manifesto.

As contribuições agregadas por classe D8 são KL e, portanto, não negativas. No grupo global, em H={1,4}, as maiores são:
- `00000000`: 0,185408978295 bits;
- `11111111`: 0,053924980962 bits;
- `00110011`: 0,002016885417 bits.

Em H={2,3}, as maiores são:
- `00000000`: 0,187487208913 bits;
- `11111111`: 0,056459913184 bits;
- `00110011`: 0,001283528537 bits.

No estrato dos 284 componentes com MI local positiva, o padrão dominante permanece o mesmo: `00000000` e `11111111` dominam em ambas as holonomias. As contribuições condicionais totais são 0,237631694255 bits em H={1,4} e 0,240166521689 bits em H={2,3}.

No complemento de MI local nula:
- H={1,4}: `00101101` contribui 0,009589733059 bits; `00000000`, 0,001378621124 bits. A soma é 0,010968354182 bits.
- H={2,3}: MI condicional é exatamente zero; só existe a classe `00000000`, cuja contribuição agregada é zero.

Os termos célula-a-célula assinados mostram compensações internas que não aparecem no total por D8. No grupo global, a soma dos termos negativos de células é −0,011934801250 bits para `00000000` e −0,022375486717 bits para `11111111` em H={1,4}; em H={2,3}, são −0,012283866951 e −0,021863139360 bits, respectivamente. Apesar desses termos negativos, a soma sobre componentes de cada classe D8 é não negativa, conforme a forma KL.

## Estado de validação da versão com rótulos canônicos

A primeira execução AH.7.8 passou com a implementação matemática corrigida. Em seguida, os 30 rótulos canônicos D8 foram incorporados diretamente à saída do script para tornar o artefato autoexplicativo. A CI disparada por essa alteração de rótulos (`49905354852`) ainda estava em fila no momento deste registro; os valores acima provêm do artefato da execução aprovada anterior, cujos cálculos são idênticos e diferem apenas por não repetir os nomes canônicos em cada linha.


### Homologação final da saída com rótulos canônicos

A CI final [49905354852](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49905354852) concluiu com sucesso após incorporar os 30 rótulos canônicos D8 ao JSON. Artefato final: `17049086470`; SHA-256 ZIP `c31eea26a19c89b0bfc82e73c4a98c9da48379658a88c5770f828007bc390ee9`; SHA-256 JSON `ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b`, conferido contra o manifesto interno.

A CI final executou com sucesso os quatro testes sintéticos, baixou o censo AH.7.1 fixo, calculou a decomposição e publicou o artefato. Os valores acima foram conferidos no artefato final, agora com `canonical_word` em cada classe D8.

Conclusão homologada: no complemento de MI local nula, a classe `00101101` contribui 0,009589733059 bits e `00000000` contribui 0,001378621124 bits em H={1,4}; H={2,3} tem MI condicional zero. Globalmente, `00000000` e `11111111` são as duas classes dominantes nas duas holonomias. As somas de contribuições KL por D8 reproduzem as MI condicionais, com resíduos inferiores a 10^-12 bits.
