# Etapa 583-CZ.3-AH.7.487 — fórmula geral da base em graus pares

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Dada a estrutura de reversão homologada para as oito classes de incidência, qual é a contagem de posições independentes dos momentos mistos em um grau total par arbitrário?

## Resultado matemático condicional

Para (n=2k), há quatro classes fixas pela reversão e dois pares de classes permutadas. Sob a identidade (S_{s^*}(p,q)=S_s(q,p)), cada classe fixa requer (k+1) representantes e cada par reverso requer (n+1) representantes. Assim:
[
N_{ind}(n)=4(k+1)+2(n+1)=4n+6.
]
Como há (8(n+1)) posições brutas:
[
N_{red}(n)=4n+2.
]

Para os graus pares (2,4,ldots,2r):
[
N_{ind}^{(le 2r)}=4r^2+10r,quad
N_{bruto}^{(le 2r)}=8r(r+2),quad
N_{red}^{(le 2r)}=4r^2+6r.
]

Para (r=4), os números são 104, 192 e 88, respectivamente, reproduzindo AH.486.

## Limite lógico

A contagem de órbitas é uma consequência combinatória da simetria, não uma prova independente da identidade de transposição em graus não auditados. AH.485 verificou a identidade na instância para graus 2, 4, 6 e 8. A proposição explicita a hipótese necessária para estender a contagem a graus pares superiores.

## Artefatos

- Proposição: `fundamentals/proposition-general-even-degree-moment-basis.md`
- Verificador: `scripts/verify_stage583cz3ah7_487_general_even_degree_count.py`
- Testes: `scripts/tests/test_stage583cz3ah7_487_general_even_degree_count.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-487.yml`

## Estado

Pendente de CI e inspeção do artefato.

## Escopo

Resultado de contagem para momentos mistos do censo finito de trocas de árvores geradoras no grafo auxiliar. Não é invariante de nó ou enlace nem distribuição probabilística.


## Homologação

**Homologada** na CI `50120813300`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50120813300). Fórmulas verificadas para (n=2,4,6,8) e para (r=1,ldots,100); quatro testes unitários concluídos com sucesso. O artefato `ah487-general-even-degree-count` foi publicado e baixado. A homologação é da contagem combinatória condicional à identidade de transposição, não da validade da identidade em graus ainda não auditados.
