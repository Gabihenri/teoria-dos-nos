# AH.7.541-C15 — estabilizador da seção e comparação com mudanças de levantamento

**Data:** 31/12/2026  
**Escopo:** subgrupo de mudanças de seção que preserva a forma normal fixada no ansatz C15.

## Objetivo

Caracterizar as mudanças s'=xs que deixam inalterados, simultaneamente, o automorfismo phi e o elemento de fator u=z^q t^a, e compará-las com as mudanças de levantamento de geradores de AH.530–AH.534.

## Critério estrutural

Sob a mudança de seção,
[
phi'=Inn(x) o phi,qquad u'=x phi(x)u.
]
Logo, preservar a ação fixa exige Inn(x)=1, isto é, x pertence ao centro Z(N_c). Preservar também o fator fixo exige x phi(x)=1. Assim, o estabilizador da seção normalizada é exatamente
[
S_fix={x em Z(N_c): x phi(x)=1}.
]
Essa caracterização é estrutural; não afirma que o estabilizador seja finito.

## Comparação com AH.530–AH.534

As mudanças de AH.530 alteram os levantamentos dos quatro geradores por t_i'=z^{r_i}t_i, induzindo a ação afim nos parâmetros (b,q), enquanto mantêm os comutadores c_ij. Essas operações mudam a apresentação escolhida dos geradores de N_c; não são, em geral, a mesma operação que substituir a seção do quociente por s'=xs.

Portanto:
- a ação de AH.530 é uma ação de mudanças de levantamento dos geradores internos;
- S_fix é o estabilizador de uma seção externa que preserva simultaneamente phi e u;
- pode haver interseção entre as ações quando uma mudança de coordenadas internas induz uma mudança de seção compatível, mas isso precisa ser demonstrado caso a caso;
- não se identificam as órbitas de AH.532–AH.534 com classes de cohomologia apenas por essa comparação.

## Verificador

O arquivo verificadores/ah7541_c15_fixed_section_stabilizer.py verifica o critério em uma janela simétrica v_i em {-1,0,1}, k em F2, para todos os parâmetros admissíveis enumerados. A janela é apenas uma auditoria computacional local: não prova que todos os elementos do estabilizador foram encontrados nem que ele seja finito.

## Classificação

- **Demonstrado estruturalmente:** caracterização do estabilizador S_fix.
- **Verificado computacionalmente:** consistência do critério na janela finita declarada.
- **Em aberto:** cálculo integral do estabilizador para cada representante; interseção exata com as ações de AH.530; equivalência de extensões em geral; completude do ansatz e classe de Whitehead em C15.

## Próximo passo

AH.542 deve calcular o núcleo inteiro de I+H, pois a condição vetorial de x phi(x)=1 implica (I+H)v=0, e então resolver a condição central restante em F2. Isso permitirá substituir a janela finita por uma descrição exata do estabilizador.
