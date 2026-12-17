# Etapa 583-CZ.3-AH.7.498 — ranking combinádico de suporte esparso

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta
Em vez de serializar todos os possíveis pares de coordenadas, é possível codificar apenas as posições ocupadas e suas multiplicidades, sem perder informação?

## Resultado matemático
Para universo ordenado de tamanho \(K\), suporte de tamanho \(s\) e multiplicidade total \(T\), o suporte é um subconjunto de tamanho \(s\) e as multiplicidades ordenadas são uma composição positiva de \(T\) em \(s\) partes. Os rankings combinádicos codificam esses dois objetos bijetivamente.

A quantidade de histogramas possíveis sob esses metadados é \(\binom Ks\binom{T-1}{s-1}\). Portanto, dois inteiros de largura fixa com os comprimentos especificados no protocolo atingem o limite por componente.

## Implementação
O verificador inclui ranking e unranking de combinações em ordem colex, conversão de multiplicidades em separadores e reconstrução exata do histograma. Testes cobrem suporte vazio? Não: o modelo desta etapa exige \(s\ge1\) e multiplicidades positivas; casos vazios devem ser tratados por uma convenção separada, a ser especificada se necessária.

## Estado
Demonstração combinatória registrada. Implementação e CI pendentes. Não declarar redução efetiva de bytes até medir os histogramas reais e contabilizar todos os metadados.

## Limites de interpretação
O método codifica histogramas esparsos em um universo finito conhecido. Não é, por si, compressão prática, nem invariante topológico. O custo de descrever universo, classe, limites, \(s\), \(T\), ordem e versão do esquema pode eliminar eventual economia.


## Homologação computacional

- Workflow: [50125918798](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50125918798) — concluído com sucesso.
- Job `sparse-combinadic`: verificador, resumo, publicação do artefato e testes unitários concluídos com sucesso.
- Artefato: `ah498-sparse-combinadic`, ID `17150270895`, SHA-256 `7c9b9e35f0e74916ee59bed593870311792f18b0cab3dc4078ba2feda25a5277`.
- O verificador percorreu 2.345 histogramas em casos exaustivos pequenos e confirmou reconstrução exata.
- A homologação é do método e da implementação em universos finitos de teste. A aplicação ao censo real de trocas ainda não foi realizada; nenhuma economia efetiva de armazenamento foi reivindicada.
