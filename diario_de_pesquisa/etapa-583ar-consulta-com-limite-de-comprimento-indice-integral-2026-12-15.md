# Etapa 583-AR — consulta com limite de comprimento no índice integral

**Data:** 15/12/2026  
**CI:** [execução 49670720369](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49670720369), sucesso.  
**Artefato:** `borromean-stage583ar-length-bounded-query`, ID `16942150041`.

Os postings do índice completo foram ordenados por comprimento de palavra, permitindo limitar a consulta antes de percorrer os candidatos.

Por alvo, foram feitas 64 consultas de (p); oito delas foram verificadas por força bruta em todo (D_2), totalizando 10.070.696 pares por alvo. Os conjuntos de candidatos coincidiram exatamente nas oito consultas verificadas. As 64 consultas indexadas produziram 692, 694 e 692 candidatos agregados, respectivamente. O controle positivo foi recuperado.

**Limite:** a validação de igualdade cobre oito consultas por alvo, não todas as palavras (p). Nenhuma conclusão sobre (C^6).
