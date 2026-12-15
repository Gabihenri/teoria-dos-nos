# Etapa 502 — cálculo exato do polinômio de Jones do enlace de Borromeu — 15/12/2026

## Objetivo
Calcular o polinômio de Jones do fecho da trança $(\sigma_1\sigma_2^{-1})^3$, cuja identificação como enlace de Borromeu foi tratada separadamente na Etapa 497. Esta etapa audita o cálculo algébrico e as convenções; não usa o Jones como prova de identificação.

## Convenções
Usamos o colchete de Kauffman com
\[
\delta=-A^2-A^{-2},\qquad \langle\bigcirc\rangle=1,
\]
e, para cruzamento positivo, suavizações com pesos $A$ e $A^{-1}$, trocados no cruzamento negativo. A normalização é
\[
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
\]
A trança possui seis cruzamentos e writhe zero.

## Auditoria combinatória do fecho
A permutação induzida pela palavra é a identidade em três fios; portanto, o fecho tem três componentes. Acompanhando os rótulos dos fios em cada cruzamento, as somas algébricas por par de componentes são todas zero. Consequentemente, os três números de ligação par a par são zero. Isso é compatível com a identificação Borromeana, mas não basta, isoladamente, para prová-la. A identificação geométrica/documental está na Etapa 497.

## Soma de estados e verificação independente
Foram enumeradas as $2^6=64$ escolhas de suavização. Para cada estado, o número de círculos foi calculado de duas maneiras:
1. estrutura disjoint-set union (união-busca);
2. busca em profundidade no grafo explícito de conexões, cujos vértices têm grau dois.

As duas contagens coincidiram em todos os estados. A distribuição foi: 16 estados com 1 círculo, 30 com 2, 16 com 3 e 2 com 4. A soma foi comparada simbolicamente com o avaliador de fechos de tranças da Etapa 460.

## Resultado
O colchete obtido é
\[
\langle D\rangle=-A^{12}+3A^8-2A^4+4-2A^{-4}+3A^{-8}-A^{-12}.
\]
Como o writhe é zero, a normalização não altera o colchete além da substituição $q=A^{-4}$. Assim,
\[
\boxed{V_{\mathrm{Bor}}(q)=-q^3+3q^2-2q+4-2q^{-1}+3q^{-2}-q^{-3}.}
\]
A substituição $q\mapsto q^{-1}$ deixa o polinômio inalterado; o cálculo do espelho, por inversão de todos os sinais de cruzamento, reproduz essa simetria na convenção fixada.

## Interpretação e limites
O certificado confirma o cálculo para a apresentação de trança especificada. O polinômio de Jones não é um invariante completo: igualdade de Jones não implica equivalência de enlaces. Também não se usa o resultado para identificar um diagrama arbitrário como Borromeu. A identificação do fecho continua apoiada na auditoria separada da Etapa 497.

A verificação de conectividade usa algoritmos diferentes para contar componentes dos estados, mas ambos implementam a mesma expansão de Kauffman; a comparação com a Etapa 460 é uma checagem cruzada de implementação, não uma prova independente da teoria do colchete. A soma direta tem custo exponencial no número de cruzamentos.

## Arquivos e CI
- Verificador: scripts/borromean_stage502_borromean_jones_audit.py
- Certificado: certificados/borromean_stage502_borromean_jones.json
- Workflow: .github/workflows/borromean-stage502.yml

Nenhuma alegação de novidade ou prioridade. O cálculo é uma reprodução exata, auditável e restrita à apresentação indicada.

## Execução reprodutível
- CI: execução 49598451963, conclusão success.
- Artefato: borromean-stage502-jones-certificate, ID 16909075495.
- SHA-256 do ZIP conforme metadado do artefato: a0dcd74af6b06a84578688bbcb40435551e1bde2482b56c820bb690b4902149a.
- SHA-256 do JSON extraído: b62b2f74e895071f8419ceddc35276a864cf5121d67fa2ce953e483f7c27161c.
- O certificado foi preservado em certificados/borromean_stage502_borromean_jones.json.
