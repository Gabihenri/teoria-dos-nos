# AH.7.616 — auditoria de acesso ao pacote-fonte e especificação do pedido de esclarecimento G2

**Data:** 17/12/2026  
**Artigo:** Avishy Carmi e Eliahu Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, (G2).

## 1. Fonte primária textual confirmada

A versão HTML oficial foi aberta novamente. Na prova de (G2), linhas 2151–2163, os autores:
- definem o estado excepcional (Xi_s=([s,s;s,s];Z={s}^L));
- identificam dois crossings extremos distintos (z_L,z_R);
- afirmam que, no extremo esquerdo, o movimento R3 desliza (z_L) através da seed strand, seguido de R1;
- afirmam que a sequência idêntica no extremo direito remove (z_R);
- declaram a isotopia relativa a (partialDelta_s).

As linhas 2165–2166 exibem a sequência gráfica local R3→R1. As linhas 2195–2200 exibem separadamente a sequência global para L=3: (2R3), depois (2R1), depois (R2). Esta distinção entre ilustração local e global permanece essencial.

## 2. Tentativa de obter os arquivos-fonte

Foi tentado o endpoint público de e-print da versão específica:
`https://arxiv.org/e-print/2606.22410v1`.

O navegador de pesquisa não conseguiu abrir o endpoint (erro de acesso interno). Uma tentativa de transferência pelo ambiente de execução também falhou por indisponibilidade de resolução DNS. Portanto, **não foi obtido o pacote-fonte**, não foram listados arquivos TeX/TikZ, e não foi calculado hash ou inventário de figuras.

Isso é uma limitação de acesso desta sessão, não evidência de que o pacote não exista ou de que os autores não tenham enviado fontes.

## 3. Estado do que é auditável sem o pacote

A fonte HTML confirma a alegação matemática dos autores e a ordem dos movimentos, mas a auditoria independente continua sem:
- fronteira explícita de (Delta_s) e seis portos formalmente definidos;
- tabela de incidência dos três strands e três crossings;
- convenção explícita de over/under em cada crossing local;
- correspondência de portos antes/depois;
- demonstração visual independente de que os discos locais não contêm outros arcos/crossings.

O HTML transforma os painéis em imagens; a leitura dos traços manuscritos não fornece, com segurança, toda a estrutura combinatória necessária para um certificado.

## 4. Pedido técnico de esclarecimento preparado

Caso seja necessário consultar os autores, as perguntas mínimas e não ambíguas são:

1. **Disco de suporte:** qual é a definição precisa do disco (Delta_s) em cada uma das duas aplicações R3? A circunferência verde representa exatamente (partialDelta_s) ou apenas destaca a região?
2. **Portos:** quais são os seis pontos de interseção de (partialDelta_s) com os três arcos? Poderiam fornecer sua ordem cíclica e uma identificação consistente antes/depois do R3?
3. **Crossings:** quais são os três crossings entre os strands (A,B,C) no disco, e qual strand está over em cada crossing antes e depois?
4. **Orientação e sinais:** quais são as orientações dos três strands e os sinais dos crossings sob uma convenção declarada?
5. **Isotopia relativa à fronteira:** existe uma isotopia explícita do tangle no disco, fixa ponto a ponto em (partialDelta_s), que realiza o R3 seguido do R1? Poderiam fornecer uma figura vetorial, um diagrama com over/under inequívoco ou uma descrição por braid/tangle?
6. **Simetria do extremo direito:** a segunda aplicação é literalmente a imagem refletida/orientada da primeira? Qual transformação do plano e quais mudanças de orientação/sinal são usadas?

O pedido não presume erro dos autores; solicita os dados necessários para reproduzir independentemente a operação.

## 5. Conclusão e decisão

A tentativa de acesso ao pacote-fonte não foi concluída. A evidência textual oficial para a sequência 2R3→2R1→R2 e para a isotopia relativa à fronteira continua confirmada, mas não substitui uma reconstrução independente dos dois movimentos R3.

**Veredito:** G2 permanece não homologada e não refutada. Não foram alterados os templates de certificado nem os verificadores, pois ainda não há dados geométricos confiáveis para instanciá-los.

## 6. Próxima etapa

A próxima etapa será preparar um e-mail técnico curto aos autores com as seis perguntas acima, sem enviá-lo automaticamente. Em paralelo, poderá ser feita uma auditoria independente da coerência entre a descrição de (G2), a contabilidade (Lmapsto L-2) e a inserção posterior do par R2, mantendo separadas a validade textual e a verificação geométrica.
