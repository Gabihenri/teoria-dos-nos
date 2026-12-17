# Correção metodológica — auditoria de G2 no preprint Carmi–Cohen v1

**Data:** 17/12/2026  
**Escopo:** corrigir a interpretação dos resultados do verificador PD publicado nesta pesquisa.

## 1. Correção explícita

A conclusão anterior de que o endpoint alegado em G2 não seria isotópico ao diagrama inicial foi prematura e deve ser retirada.

O verificador `scripts/verify_carmi_cohen_g2_bracket.py` calcula corretamente o bracket para os três códigos PD que lhe foram fornecidos. A CI `50135355763` certifica a execução e a aritmética desses códigos. Ela **não** certifica que os códigos PD sejam transcrições fiéis das figuras do artigo, nem que representem as configurações inicial, intermediária e final pretendidas pelos autores.

Em particular, o rótulo anterior `ACTUAL_PICTURED_ENDPOINT` não está justificado por uma reconstrução independente dos portos e da ordem cíclica nas figuras originais. O resultado de span 20 e a igualdade por fator monomial são, portanto, apenas propriedades do código PD inserido, não uma conclusão sobre o desenho do artigo.

## 2. O que o PDF original efetivamente mostra

Foi obtido e lido o PDF integral de arXiv:2606.22410v1, 62 páginas. Na página impressa 45, G2 declara que, para o estado excepcional, desliza o cruzamento residual de extremidade sobre o fio do seed por um movimento R3 e remove-o por R1; repete a sequência na outra extremidade. Em seguida insere um par R2 cancelável de sinais ((s,-s)), recuperando um estado residual de comprimento L com um sinal oposto. A página impressa 46 ilustra o procedimento para L=3, incluindo dois R3, dois R1 e um R2.

A transcrição textual está em Carmi–Cohen, arXiv:2606.22410v1, §5.6, G2, páginas impressas 45–46. A página 45 e a figura da página 46 foram inspecionadas visualmente nesta etapa.

A leitura das figuras não foi ainda convertida por nós em um código PD independente. Não há base suficiente, neste momento, para afirmar que G2 falha.

## 3. Revisão externa e separação das objeções

A revisão externa de Caleb Barnett, *Carmi–Cohen obstruction: exact claim and dependency review* (03/11/2026), §5, itens 1–7, afirma explicitamente que a objeção do grau residual não fornece um veredito isolado sobre G2. Ela distingue:
- a possível incompatibilidade no pacote universal de compressão residual;
- a validade local de G2, que exige auditoria geométrica própria;
- a conclusão principal de detecção do unknot, que não é refutada por um exemplo de grau residual.

Essa revisão externa é uma análise matemática não equivalente a revisão por pares. Ela é usada como fonte de delimitação do escopo, não como autoridade final.

## 4. Estado válido dos resultados

**Mantido:**
- a rotina de soma de estados enumera exatamente os 128 estados para cada PD fornecido;
- os três polinômios e spans calculados são resultados aritméticos válidos para aqueles códigos;
- a CI `50135355763` passou;
- a recorrência residual e sua mudança de base foram reproduzidas algebricamente, condicionadas à identificação geométrica da família.

**Retirado:**
- a afirmação de que o terceiro PD é “o endpoint efetivamente desenhado”;
- a afirmação de que a comparação dos três PDs demonstra falha de G2;
- qualquer frase que trate a transcrição dos três PDs como já auditada independentemente a partir do PDF.

**Pendente:**
1. reconstruir, diretamente das figuras impressas 45–46, o tangle local antes e depois de cada movimento;
2. declarar convenções de orientação, sinal de cruzamento e ordem cíclica dos portos;
3. derivar os PDs sem copiar os códigos da auditoria externa;
4. calcular os brackets desses PDs independentes;
5. verificar isotopia relativa à fronteira e o papel do par R2 inserido.

## 5. Formulação autorizada

“O cálculo de bracket foi reproduzido para três códigos PD candidatos, mas a correspondência desses códigos com os diagramas de G2 ainda não foi validada independentemente. Portanto, não há conclusão nesta pesquisa de que G2 falhe.”

A objeção ao limite uniforme do grau residual permanece uma linha separada de investigação, também condicionada à identificação geométrica do estado residual.

## Fontes primárias e de auditoria

- Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, G2, pp. 45–46: https://arxiv.org/abs/2606.22410.
- Caleb Barnett, *Carmi–Cohen obstruction: exact claim and dependency review*, 03/11/2026, §5: https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/work/paper/carmi-cohen-obstruction/claim-review.md.
