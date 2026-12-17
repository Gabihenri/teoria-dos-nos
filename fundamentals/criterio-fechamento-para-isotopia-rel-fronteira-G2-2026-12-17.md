# Critério de fechamento para isotopia relativa à fronteira

**Data:** 17/12/2026  
**Escopo:** justificar formalmente o uso de invariantes de nós/enlaces como teste negativo para equivalência de tangles em G2.  
**Status:** proposição demonstrada; aplicação aos diagramas de G2 depende de transcrição fiel.

## 1. Configuração

Seja (D\subset S^2) um disco fechado e (T_0,T_1\subset D\times[0,1]) dois tangles com o mesmo conjunto de portos marcados na fronteira lateral. Seja (E\subset (S^2\setminus\operatorname{int}D)\times[0,1]) um tangle exterior compatível com esses portos, de modo que as uniões (T_i\cup E) sejam enlaces fechados.

Uma isotopia relativa à fronteira significa uma isotopia ambiente (H_t) suportada em (D\times[0,1]) e fixa ponto a ponto na região de colagem.

## 2. Proposição — invariância sob fechamento fixo

Se (T_0) e (T_1) são isotópicos relativamente à fronteira, então, para todo fechamento exterior compatível fixo (E), os enlaces fechados (T_0\cup E) e (T_1\cup E) são isotópicos.

### Demonstração

Por hipótese, existe uma isotopia (H_t) entre (T_0) e (T_1), que é a identidade na fronteira de colagem. Estenda (H_t) a todo o espaço ambiente definindo-a como identidade fora de (D\times[0,1]). Como (H_t) fixa a região de colagem, a extensão é contínua e bem definida. O tangle exterior (E) permanece ponto a ponto fixo durante a isotopia. Portanto, a família estendida transporta (T_0\cup E) em (T_1\cup E), provando a isotopia dos enlaces fechados. (square)

## 3. Corolário — teste negativo por Jones

Se, para algum fechamento exterior compatível (E), os polinômios de Jones dos enlaces (T_0\cup E) e (T_1\cup E) forem diferentes, então (T_0) e (T_1) **não** são isotópicos relativamente à fronteira.

A contrapositiva é direta: isotopia relativa à fronteira implicaria isotopia dos fechamentos e, portanto, igualdade de qualquer invariante de enlaces, em particular do polinômio de Jones.

**Assimetria lógica:** igualdade para um fechamento não prova isotopia dos tangles. Pode haver tangles distintos que se tornam indistinguíveis sob um fechamento particular. A igualdade em vários fechamentos também é apenas evidência necessária, salvo se houver um teorema de completude específico para a família de fechamentos considerada.

## 4. Consequência para a auditoria de G2

Um protocolo de refutação pode ser:

1. transcrever independentemente os tangles orientados inicial e final da figura;
2. fixar a mesma convenção de portos e orientação;
3. escolher um fechamento exterior compatível, idêntico nos dois casos;
4. calcular os invariantes dos enlaces fechados;
5. se algum invariante diferir, rejeitar a alegação de isotopia relativa à fronteira.

Para um cálculo de bracket, é preciso normalizar corretamente para o polinômio de Jones e controlar a convenção de variável e o fator associado ao número de componentes/orientação. A comparação deve usar a mesma normalização nos dois diagramas. Um fator monomial admissível depende da convenção adotada; não se deve confundir igualdade de bracket não normalizado com igualdade literal de polinômios de Jones.

## 5. Limites

- O fechamento deve ser compatível com os mesmos portos e não pode atravessar o interior do disco de implantação.
- O diagrama fechado precisa ser transcrito corretamente; um código PD não auditado não constitui evidência sobre a figura.
- Um resultado diferente refuta a isotopia relativa à fronteira para aquela transcrição.
- Um resultado igual não demonstra isotopia.
- O critério não decide se a figura original foi transcrita corretamente.

## Referência

Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, G2, pp. 45–46: https://arxiv.org/abs/2606.22410.
