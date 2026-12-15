# Etapa 291 — Confronto orientado com a figura de Meilhan e auditoria da convenção — 15/12/2026

## 1. Fonte visual e convenção

Reinspecionamos a página impressa 4 do Exemplo 3.6 de J.-B. Meilhan, *Linking number and Milnor invariants*, arXiv:1812.03319. A figura mostra os Borromeanos orientados e os rótulos (m_i,n_i). A nota de rodapé 2 especifica que a pequena seta sob um arco representa um laço meridiano baseado no ponto de vista do leitor, descendo ao plano de projeção, enlaçando positivamente o arco e retornando.

Essa nota fixa a convenção dos meridianos positivos, mas não fornece, isoladamente, uma tabela numérica dos sinais de writhe dos seis cruzamentos.

## 2. Errata no certificado de incidências

A inspeção dos arquivos revelou que o certificado de incidências ainda continha a chave antiga `sign`, embora o script já usasse `conjugation_epsilon`. Corrigimos o certificado para manter a terminologia coerente.

Valores:
[
(epsilon_{C1},ldots,epsilon_{C6})=(+1,+1,+1,-1,-1,-1).
]
Aqui (+1) significa (u_{out}=o,u_{in},o^{-1}), e (-1) significa (u_{out}=o^{-1}u_{in}o). Esses valores são expoentes de conjugação na apresentação de Wirtinger, **não sinais de writhe**.

## 3. Comparação com os dois sistemas de rotação

Na enumeração da Etapa 289, máscara 1 em um cruzamento representa a ordem local
[
(U_{in},O_{out},U_{out},O_{in}),
]
e máscara 0 representa sua ordem reversa.

Fixamos explicitamente a calibração algébrica (epsilon=+1mapsto) bit 1. Com essa convenção:
[
(+,+,+,-,-,-)longmapsto (1,1,1,0,0,0),
]
que é a máscara binária 7. A máscara 56 é a complementar e corresponde à calibração global oposta.

O script confirma essa correspondência sem ambiguidade aritmética. Isso seleciona máscara 7 **condicionalmente à calibração declarada**.

## 4. Limite interpretativo essencial

A comparação acima não deve ser promovida a uma medição independente dos seis determinantes tangenciais na figura rasterizada. A relação de Wirtinger, a orientação dos arcos e a convenção de meridiano positivo fornecem dados orientados; porém, a tradução entre o expoente de conjugação e a rotação cíclica local depende da convenção de orientação da superfície de projeção e da regra local de Wirtinger adotada.

Portanto:
- **Resultado condicional:** máscara 7 é a escolha compatível com (epsilon=+1mapsto) bit 1.
- **Espelho:** inverter a calibração global troca 7 por 56.
- **Não afirmado:** sinais de writhe individuais, sem derivação independente dos vetores tangentes orientados.
- **Não afirmado:** isotopia marcada com a triangulação semissimplicial ou identificação dos (m_i) com cúspides.

## 5. Auditoria computacional

Novo verificador: `scripts/borromean_meilhan_orientation_match.py`.

O script confirma o vetor de expoentes, a máscara selecionada sob a calibração declarada e sua relação com a máscara espelhada. Foi adicionado ao workflow de CI.

Também corrigimos `certificados/borromean_meilhan_crossing_incidence.json`: a antiga chave `sign` foi renomeada para `conjugation_epsilon`, eliminando uma inconsistência documental que poderia sugerir incorretamente sinais de writhe.

## 6. Próxima etapa — Etapa 292

Derivar, em um modelo local orientado do plano, a relação exata entre:
1. orientação do arco superior;
2. orientação do arco inferior;
3. orientação da superfície de projeção;
4. ordem cíclica dos quatro darts;
5. forma da conjugação de Wirtinger.

A meta é provar a regra de calibração em vez de apenas declará-la. Só então avaliar se a figura e a nota de rodapé fixam uma escolha geométrica única.

## 7. Classificação

- **Verificado:** expoentes de conjugação (+,+,+,-,-,-) e consistência com máscara 7 sob calibração explícita.
- **Corrigido:** metadado antigo `sign` do certificado de incidências.
- **Condicional:** seleção do espelho.
- **Em aberto:** derivação geométrica local independente e sinais de writhe.
- **Não reivindicado:** novidade ou prioridade.


## Errata posterior — Etapa 294

A calibração provisória desta etapa foi corrigida pela derivação tridimensional da Etapa 294. Com meridianos positivos definidos pela orientação ambiente e caminhos comuns no colar superior, a relação source/target é m_target=m_O^{-1}m_source m_O. Consequentemente, para a convenção de bits da Etapa 289, bit 1 corresponde a epsilon=-1, não a epsilon=+1. O vetor (+1,+1,+1,-1,-1,-1) seleciona agora a máscara 56 (e não 7) para o plano orientado pela normal voltada ao leitor. O certificado desta etapa foi marcado como supersedido. Nenhum sinal de writhe foi inferido.
