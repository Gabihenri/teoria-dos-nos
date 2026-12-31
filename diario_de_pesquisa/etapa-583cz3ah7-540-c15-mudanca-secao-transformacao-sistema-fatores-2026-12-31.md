# AH.7.540-C15 — mudança de seção e transformação do sistema de fatores

**Data:** 31/12/2026  
**Escopo:** equivalência de descrições da extensão por mudanças de seção, dentro do ansatz C15.

## Objetivo

Derivar a transformação do fator de extensão quando se substitui o representante da classe não trivial de C2 por s'=xs, com x em N_c, e distinguir essa operação de uma classificação completa por cohomologia.

## Fórmula de mudança de seção

Seja alpha:C2 x C2 -> N_c o sistema de fatores normalizado da etapa AH.539, com alpha(1,1)=u=z^q t^a. Para uma mudança de seção lambda:C2 -> N_c, lambda(0)=1, lambda(1)=x, a transformação é
[
alpha'(e,d)=lambda(e) phi^e(lambda(d)) alpha(e,d) lambda(e+d)^{-1}.
]
Em particular,
[
u'=alpha'(1,1)=x phi(x)u.
]
A ação associada ao novo representante s'=xs é
[
phi'(n)=x phi(n)x^{-1}=Inn(x) o phi(n).
]

## Compatibilidade das novas relações

Partindo de phi^2=Inn(u) e phi(u)=u, obtém-se:
[
(phi')^2=Inn(x phi(x)) o phi^2=Inn(x phi(x)u)=Inn(u'),
]
e
[
phi'(u')=x phi(x phi(x)u)x^{-1}=x phi(x)u=u'.
]
Portanto, a mudança de seção preserva as condições de consistência da extensão. Essa é a transformação não abeliana do sistema de fatores no caso do quociente C2.

## Verificador e alcance

O verificador verificadores/ah7540_c15_section_change_coboundary.py testa as identidades em um conjunto finito simétrico de elementos x=(v,k), com v_i em {-1,0,1} e k em F2, para todos os parâmetros admissíveis enumerados. A prova geral das fórmulas acima é algébrica e não depende dessa enumeração.

## Distinções essenciais

1. **Mudança de seção:** altera a descrição do fator e a ação associada, sem alterar a extensão abstrata.
2. **Mudança de levantamento de geradores:** é uma subclasse de mudanças internas, parametrizada por escolhas específicas de x; não deve ser confundida com todas as equivalências.
3. **Cohomologia ordinária H2(G;A):** classifica extensões centrais/abelianas sob as hipóteses apropriadas de módulo abeliano. Aqui o núcleo N_c é não abeliano; a transformação acima é um sistema de fatores não abeliano e não autoriza, por si só, identificar as órbitas anteriores com classes de um grupo H2.

## Classificação

- **Demonstrado estruturalmente:** fórmula de mudança de seção e preservação das condições de consistência.
- **Verificação computacional:** identidades recalculadas para o conjunto finito de mudanças de seção descrito acima.
- **Em aberto:** descrição do conjunto completo de equivalências de extensões para o problema original; relação precisa com os coeficientes/cohomologia que governam a classe de Whitehead; completude do ansatz C15 e determinação da classe de Whitehead.

## Próximo passo

AH.541 deve identificar o subgrupo de mudanças de seção que preserva a forma normal escolhida e comparar sua ação com a ação de mudanças de levantamento de geradores de AH.530–AH.534, sem presumir que as duas ações sejam iguais.
