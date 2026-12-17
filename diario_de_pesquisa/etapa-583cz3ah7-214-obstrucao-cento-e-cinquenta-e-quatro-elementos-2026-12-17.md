# Etapa 583-CZ.3-AH.7.214 — obstrução no nível dos conjuntos de 154 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{154}-D_{153}
=\binom m{154}-\binom m{153}-\sum_{r=2}^{151}\binom mr.
\]

A avaliação exata é negativa em \(m=456,457,458\) e positiva em \(m=459\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=459}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{153}\), o termo principal é \((m-153)/154\), crescente; as razões \(\binom mr/\binom m{153}\), \(r<153\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=459,\ldots,471\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{154},3\cdot2^{m-2}\},\qquad m\ge459.
\]
Em \(m=459\), o limite é
\[
1488565707357374352690074815287732527557882373093812181889227079585362661942176400493872412478249038269838320707624234393629991273416954823.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=154\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Situação da CI

Os arquivos de análise, testes e workflow foram enviados à branch \`main\), e o índice foi atualizado. Foram consultadas as execuções associadas aos commits que introduziram o workflow e sua versão de repetição; a API não retornou uma execução de Actions para esses commits. Portanto, **não há homologação de CI nem artefato remoto confirmado nesta etapa**. O resultado permanece como cálculo independente submetido à verificação automatizada pendente.

A linha de gravação do certificado foi inspecionada e contém uma única sequência de escape \`\\n\`, que produz a quebra de linha final correta no JSON.
