# Etapa 583-AF — busca exata de Van Kampen em cinco células

**Data:** 15/12/2026  
**CI:** [execução 49666163912](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49666163912), job `verify` concluído com sucesso.  
**Artefato:** `borromean-stage583af-five-cell-exact-search`, ID `16938432324`.

## Resultado

A execução compilou o verificador C++ corrigido, realizou a varredura integral dos três alvos distintos e passou pela validação independente. Para cada alvo, foram examinados todos os
\[
|D_2|\,|C|=1.258.837\times1.123=1.413.673.951
\]
pares `(p,c)`, totalizando 4.241.021.853 verificações. O tempo agregado registrado foi 67,0584 s.

| Padrão | Candidato da Etapa 582 | Relator ausente | Resultado em C⁵ | Tempo |
|---|---:|---:|---|---:|
| 0 | 13 | 2 | Nenhum preenchimento | 22,5164 s |
| 1 | 3779 | 3 | Nenhum preenchimento | 22,4454 s |
| 2 | 1168 | 1 | Nenhum preenchimento | 22,0966 s |

A redução de 45 registros para três palavras distintas é preservada pelo manifesto de origem; cada palavra representa 15 registros.

## Correção algorítmica incorporada

A rotina de complemento foi corrigida para comparar o prefixo de \((\operatorname{red}(pc))^{-1}\), e não o de \(\operatorname{red}(pc)\), com o prefixo do alvo. A identidade usada é
\[
q=\operatorname{red}\big((\operatorname{red}(pc))^{-1}w\big).
\]
O teste cruzado da rotina otimizada com o redutor literal passou, assim como o controle sintético positivo em cinco células e o controle negativo de comprimento 129. O finalizador validou independentemente a exaustividade e a estrutura do resultado.

## Conclusão delimitada

Nenhum dos três alvos pertence ao conjunto finito \(C^5\) construído com conjugadores de comprimento reduzido até 3. Isso exclui apenas preenchimentos com até cinco células dessa família finita de conjugados.

**Não** demonstra não-pertença ao fecho normal completo dos relatores: preenchimentos com seis ou mais células, ou conjugadores maiores, permanecem possíveis. Também não conclui preservação periférica, realização geométrica ou homeomorfismo de complementos.

## Próximo teste

A continuação natural é testar seis células por uma decomposição exata que reutilize \(D_2\):
\[
w=p\,c_1c_2\,q,\qquad p,q\in D_2,\quad c_1,c_2\in C.
\]
O domínio tem até \(|D_2||C|^2\) pares-centro por alvo. Antes da execução integral, a implementação deverá incluir controles positivos, comparação com redução literal, medição de memória e verificação independente do certificado.
