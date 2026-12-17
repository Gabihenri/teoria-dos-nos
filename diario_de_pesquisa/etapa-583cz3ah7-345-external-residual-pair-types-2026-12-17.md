# Etapa 583-CZ.3-AH.7.345 — tipos de incidência de duas coberturas externas no resíduo de três elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.341, AH.7.342 e AH.7.344.

## 1. Pergunta

Com unicidade universal da parte externa e exatamente dois geradores externos designados, que padrões de incidência podem cobrir um resíduo (D) de três elementos?

## 2. Classificação

Sejam (A,Bsubseteq D), com (Acup B=D). A unicidade da cobertura por ({A,B}), entre subfamílias dos dois geradores, equivale a ambos serem indispensáveis. Isso ocorre exatamente quando:
[
A\setminus B\ne\varnothing,qquad B\setminus A\ne\varnothing.
]
Para (|D|=3), há somente dois tipos, a menos de permutação dos elementos e troca de A com B:

**Tipo I — partição disjunta 1+2**
[
A\cap B=\varnothing,quad \{|A|,|B|\}=\{1,2\}.
]
Cada conjunto é inteiramente privado.

**Tipo II — sobreposição 2+2**
[
|A|=|B|=2,quad |A\cap B|=1,
]
com um elemento privado distinto em cada conjunto.

A enumeração de todos os pares ordenados de subconjuntos de (D=\{1,2,3\}) encontrou exatamente 12 pares admissíveis: seis de cada tipo.

## 3. Posição da testemunha AH.7.335

No resíduo (D=\{7,8,9\}):
[
B_5\cap D=\{7,8\},\qquad
B_6\cap D=\{7,9\}.
]
Logo, a testemunha pertence ao Tipo II:
- elemento comum: 7;
- testemunho privado de B5: 8;
- testemunho privado de B6: 9.

A classificação mostra que o padrão sobreposto não é imposto pela unicidade externa isoladamente: o tipo disjunto 1+2 também é possível. Portanto, a sobreposição observada em AH.7.335 é uma escolha estrutural da testemunha, não uma consequência do teorema de unicidade externa.

## 4. Relação com AH.7.344

A matriz identidade das incidências internas sobre (B_4) e a classificação externa acima são certificados de partes diferentes da família. A enumeração atual não demonstra que uma delas determine a outra. O próximo problema é investigar se condições adicionais de fibras completas e incidência global acoplam os dois tipos.

## 5. Verificação

O verificador percorre os (8^2=64) pares ordenados ((A,B)), seleciona os que cobrem D e têm elemento privado em cada conjunto, e classifica os tipos. Quatro testes verificam a contagem, a dicotomia e a posição exata de AH.7.335.

**Conclusão:** classificação combinatória completa para dois geradores e resíduo de três elementos. Não é obstrução geométrica nem classificação de famílias com mais geradores.

## 6. Arquivos

- `scripts/verify_stage583cz3ah7_345_external_residual_pair_types.py`
- `scripts/tests/test_stage583cz3ah7_345_external_residual_pair_types.py`
- `.github/workflows/verify-stage583cz3ah7-345.yml`

**Estado inicial:** CI pendente.
