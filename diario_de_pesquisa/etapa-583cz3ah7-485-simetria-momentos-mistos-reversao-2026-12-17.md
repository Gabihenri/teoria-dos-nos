# Etapa 583-CZ.3-AH.7.485 — simetria por transposição dos momentos mistos sob reversão

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A involução de reversão AH.479, que troca o sinal de (Delta=X-Y), também induz uma simetria mais fina nos momentos mistos das fronteiras brutas (X=|E(W,B)|) e (Y=|E(U,W)|)?

## Identidade a auditar

Se a reversão troca os papéis de (W) e (U), então (X) e (Y) são permutados. Para a classe de incidência (s=(a,b,c,u)), a classe reversa é (s^*=(b,a,c,u)). A identidade candidata é
[
S_{s^*}(p,q)=S_s(q,p),qquad
S_s(p,q)=sum_{xin s}X(x)^pY(x)^q.
]
Nas classes auto-reversas, isso se reduz a (S_s(p,q)=S_s(q,p)).

## Auditoria

O verificador reutiliza a reconstrução integral homologada AH.484 e testa todas as monomiais de graus totais 2, 4, 6 e 8 nas oito classes. São 24 momentos mistos por classe, totalizando 192 igualdades de transposição. Verifica também a igualdade das cardinalidades entre classes reversas.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_485_mixed_moment_reversal.py`
- Testes: `scripts/tests/test_stage583cz3ah7_485_mixed_moment_reversal.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-485.yml`

## Estado

Pendente de execução, inspeção do artefato e CI verde. A simetria é uma consequência esperada da bijeção de reversão, mas sua realização nos momentos mistos calculados da instância ainda precisa de auditoria integral. O resultado, se confirmado, permanece no grafo auxiliar de árvores geradoras; não é invariante de nó ou enlace.


## Homologação

**Homologada** na CI `50119664357`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50119664357). Cálculo integral, resumo, artefato e três testes unitários concluídos com sucesso; artefato baixado e inspecionado.

Foram confirmadas 192 igualdades de transposição dos momentos mistos (graus totais 2, 4, 6 e 8), em 828.696 trocas válidas e oito classes. As quatro classes auto-reversas satisfazem simetria interna (S(p,q)=S(q,p)); os dois pares de classes reversas satisfazem a igualdade após transposição. Classes reversas têm cardinalidades iguais.
