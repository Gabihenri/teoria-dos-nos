# Etapa 583-CZ.3-AH.7.7 — decomposição do termo entre componentes por classe de holonomia

**Data:** 16/12/2026  
**Estado:** pergunta e protocolo registrados; implementação e CI pendentes.

## Motivação

AH.7.6 mostrou que o termo de correção entre componentes I(W;C)−I(W;C|H) é negativo na matriz global e no estrato de MI local positiva, mas positivo no complemento de MI local nula. O termo I(W;C|H) é uma média ponderada das associações entre classe D8 e identidade do componente dentro de cada classe de holonomia. A próxima etapa deve identificar quanto cada holonomia contribui para essa média e se o sinal da correção é sustentado pelas duas classes ou dominado por uma delas.

## Variáveis e cálculos

Para cada distribuição (global, 284 componentes com MI local positiva e 20.625 componentes do complemento), calcular:

1. P(H={1,4}) e P(H={2,3}) pelas contagens brutas;
2. I(W;C | H={1,4}) e I(W;C | H={2,3});
3. contribuições ponderadas P(H=h) I(W;C | H=h), cuja soma deve reproduzir I(W;C|H) da AH.7.6;
4. entropia H(C|H=h) e número de componentes efetivamente presentes em cada estrato;
5. distribuições marginais P(W|H=h) e top classes D8 por massa;
6. termo de correção I(W;C)−Σ_h P(h)I(W;C|H=h), reconciliado com AH.7.6.

## Verificações

- Reutilizar o mesmo censo AH.7.1 (run 49803451685, artifact 17008002286).
- Reconciliar as 60 células globais e os estratos de componentes com AH.7.6.
- Exigir soma das contribuições ponderadas igual a I(W;C|H), tolerância 10^-12 bits.
- Exigir reprodução do termo entre componentes AH.7.6, tolerância 10^-12 bits.
- Executar controles sintéticos com H ausente em um dos estratos e com associação W-C assimétrica entre holonomias.

## Hipótese descritiva a testar

No complemento AH.7.5, os 20.580 componentes da classe D8 `00101101` suportam apenas H={1,4}, enquanto os 45 componentes `00000000` suportam ambas as holonomias. A decomposição por H deve quantificar como essa assimetria se manifesta em I(W;C|H), sem pressupor que a contribuição de cada holonomia seja causal ou topologicamente fundamental.

## Limites

É uma decomposição exata da distribuição empírica finita ponderada por decomposições brutas. Não implica causalidade, independência IID, invariância topológica ou universalidade.


## Resultado homologado

- CI final: [run 49904705359](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49904705359), success. Os três controles sintéticos passaram; o censo AH.7.1 fixado foi baixado; a análise completa e a publicação do artefato passaram.
- Artefato: `17050235249`, `borromean-stage583cz3ah7-7-holonomy-strata`; SHA-256 do ZIP: `b455ec8f3ec756d1f6941407d529103edca994b9f25f6fcaf8f1be71d4d5e466`. SHA-256 do JSON: `3c148ec65045b85370fb42e867e0dcdfbdbacaa1ed401a98909ece7a6bd18d60`, conferido com o manifesto interno.
- Global (20.909 componentes, 629.743.355.272 decomposições): H={1,4} tem massa 62,4420%, MI condicional I(W;C|h)=0,2420427708 bits e contribuição ponderada 0,1511364004 bits; H={2,3} tem massa 37,5580%, MI condicional 0,2456287381 bits e contribuição ponderada 0,0922531872 bits. H={1,4} tem massa em 20.909 componentes; H={2,3}, em 329.
- Estrato de MI local positiva (284 componentes): as duas holonomias têm massa nos 284 componentes. I(W;C|h) = 0,2376316943 bits para H={1,4} e 0,2401665217 bits para H={2,3}; contribuições ponderadas = 0,1484001978 e 0,0901833326 bits, respectivamente.
- Complemento de MI local nula (20.625 componentes; 822.745.320 decomposições): H={1,4} contém 465.668.700 decomposições (56,5994%), I(W;C|h)=0,01096835418 bits e contribuição ponderada = 0,006208019795 bits. H={2,3} contém 357.076.620 decomposições (43,4006%), distribuídas em 45 componentes, mas todas na classe D8 00000000; portanto I(W;C|h)=0 e contribuição ponderada = 0.
- Assim, no complemento, toda a informação condicional entre W e C dada H vem da classe H={1,4}; H={2,3} tem 45 componentes ocupados, mas nenhuma variação de W entre eles. Isso reproduz exatamente I(W;C|H)=0,006208019795 bits da AH.7.6.
- A soma das contribuições ponderadas por H reproduz I(W;C|H) nos três estratos; os resíduos da regra da cadeia AH.7.6 são −1,49×10^-16 bits (global), 8,79×10^-16 (MI positiva) e −6,07×10^-18 (complemento).

## Interpretação e limite

A diferença entre as duas holonomias não é apenas de peso: a classe {2,3} está concentrada em 329 componentes na distribuição global, e no complemento sua ocupação ocorre em apenas 45 componentes e uma única classe D8. Isso zera a MI condicional W–C nesse estrato, enquanto a classe {1,4} carrega integralmente o termo I(W;C|H) do complemento. No estrato positivo, por outro lado, ambas as holonomias ocupam todos os 284 componentes e apresentam MI condicional semelhante.

Os resultados são descrições exatas da distribuição empírica finita ponderada pelas decomposições brutas. Não sustentam causalidade, independência IID, mecanismo topológico ou invariância do enlace.
