# Etapa 583-CZ.3-AH.7.39 — massa de classe e normalização da influência local

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.38 encontrou associações fortes entre a influência de inserção na vizinhança de Q* e C8_total por componente, dimensões das assinaturas e suporte matricial. Porém, os perfis inseríveis apresentam multiplicidades muito diferentes. A comparação por C8_total por componente pode misturar tamanho individual do componente com número de componentes pertencentes à classe.

## Objetivos

1. Calcular a massa C8 total da classe, multiplicidade × C8_total por componente, e as massas de classe por holonomia.
2. Comparar a média e o máximo de |I6| com C8_total por componente, C8 total da classe e massa por holonomia.
3. Calcular medidas normalizadas de influência por C8 individual, C8 total da classe e massa total por holonomia, com denominadores nulos tratados explicitamente.
4. Estratificar as 15 classes inseríveis por multiplicidade, comparar distribuição e ordenação dos efeitos dentro de cada estrato e destacar o grupo de multiplicidade 35 (P01, P09, P10, P17, P25).
5. Testar se P25 e P17 continuam extremos quando comparados apenas a classes de mesma multiplicidade e se sua ordem relativa muda após normalização.
6. Separar efeito bruto, efeito por componente e efeito por massa total da classe; nenhuma razão normalizada será tratada automaticamente como medida causal ou superior.

## Método e controles

Os artefatos AH.7.37 e AH.7.38 serão verificados por SHA-256. As massas de classe serão produtos inteiros de multiplicidade por contagens certificadas. Razões e médias serão calculadas em precisão arbitrária, preservando os valores decimais de |I6|. Serão reportadas associações descritivas, sem p-valores ou inferência.

O estrato de multiplicidade 35 será explicitamente enumerado e validado com cinco classes. Estratos com uma única classe serão reportados sem correlação interna. Denominadores nulos ou efeitos na escala numérica de 10^-70 serão identificados, não convertidos em evidência de efeito.

## Critério de conclusão

A etapa só poderá ser homologada após reconciliação das 15 classes e suas massas, validação dos sete estratos de multiplicidade, testes sintéticos para razões e agregações, CI aprovada e artefato baixado/conferido por SHA-256.

## Limites interpretativos

A normalização é uma análise descritiva de escala sobre a vizinhança finita da AH.7.37. Não demonstra mecanismo causal, independência, significância estatística, invariância por isotopia ou universalidade.
