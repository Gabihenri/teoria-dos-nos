# Etapa 583-CZ.3-AH.7.45 — concentração combinatória dos sextuplos significativos

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.44 reduziu o suporte potencial não nulo em {2,3} a 1.716 sextuplos formados pelas treze classes ativas. Os censos AH.7.35 registraram 48 e 45 sextuplos acima de 0,01 bit, e oito e dois acima de 0,1 bit, em {1,4} e {2,3}. Esta etapa quantifica a concentração combinatória desses subconjuntos e a concordância entre holonomias.

## Objetivos

1. Extrair, nos 74.613 sextuplos por holonomia, os conjuntos acima dos limiares 0,01 e 0,1 bit.
2. Verificar que todos os sextuplos significativos pertencem ao universo ativo de 1.716 combinações das treze classes.
3. Calcular interseção, diferenças simétricas e Jaccard entre as holonomias para cada limiar.
4. Contar frequência de cada classe e de cada par de classes nos sextuplos significativos.
5. Comparar a concentração de classes/p pares no limiar 0,1 com a do limiar 0,01, sem confundir frequência de participação com contribuição causal.
6. Verificar separadamente a presença do sextuplo dominante Q*=P04–P05–P11–P18–P20–P24.

## Método e controles

A fonte será o artefato homologado AH.7.35, validado por SHA-256. A lista de treze classes ativas será o complemento exato das nove classes de massa nula certificadas em AH.7.43. A enumeração dos sextuplos será reconciliada com C(22,6)=74.613 e C(13,6)=1.716. Frequências de classe e pares serão calculadas por contagem direta, e os conjuntos de sextuplos serão comparados por identidade literal dos rótulos.

## Critério de conclusão

Homologação somente após validação do censo completo, reconciliação das cardinalidades e dos conjuntos significativos com os totais AH.7.35, testes sintéticos de interseção/frequência, CI verde e artefato baixado/conferido por SHA-256.

## Limites interpretativos

Frequência de participação não é efeito marginal nem causalidade. Os limiares são operacionais e o universo é finito e rotulado. A análise não estabelece invariância por isotopia ou universalidade.
