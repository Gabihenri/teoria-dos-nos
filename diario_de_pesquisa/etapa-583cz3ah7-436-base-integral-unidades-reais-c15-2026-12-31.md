# Etapa 583-CZ.3-AH.7.436 — homologação da base integral de unidades reais em condutor 15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão e dependências

A AH.7.435 provou por determinante intervalar que \(\eta_2,\eta_4,u_5\) são multiplicativamente independentes. Esta etapa fecha a questão do índice, retomando a descrição explícita do grupo circular de Sinnott registrada na AH.7.430 e o índice \([E(K^+):C(K^+)]=1\) estabelecido pela fórmula de Sinnott na auditoria AH.7.429.

Aqui
\[
K^+=\mathbb Q(\zeta_{15}+\zeta_{15}^{-1}),\qquad
\theta=\zeta_{15}+\zeta_{15}^{-1}.
\]

## 2. Grupo circular completo

Pela definição de Sinnott, o grupo circular real é gerado por \(-1\) e pelas normas ao subcampo real das unidades ciclotômicas provenientes de todos os divisores do condutor 15.

Os divisores próprios não triviais são 3 e 5:
- o divisor 3 tem subcampo real \(\mathbb Q\), não acrescentando posto livre;
- o divisor 5 fornece a unidade \(u_5=1+\zeta_{15}^3+\zeta_{15}^{-3}\).

O divisor 15 fornece, módulo inversão \(a\sim-a\), as classes \(a=1,2,4,7\). A classe \(a=1\) dá 1; as demais dão \(\eta_2,\eta_4,\eta_7\). Portanto, com a convenção de grupo circular usada na AH.7.430,
\[
C(K^+)=\langle-1,u_5,\eta_2,\eta_4,\eta_7\rangle.
\]
Esta igualdade é a descrição explícita dos geradores por divisores do condutor, não uma inferência a partir do posto.

## 3. Eliminação exata do gerador redundante

A AH.7.434 demonstrou em \(\mathbb Z[\theta]\):
\[
\eta_4u_5^4=\eta_2\eta_7.
\]
Como todos os elementos são unidades, isso equivale a
\[
\eta_7=\eta_4u_5^4\eta_2^{-1}.
\]
Logo
\[
C(K^+)=\langle-1,\eta_2,\eta_4,u_5\rangle.
\]
Não há perda de geradores: a igualdade é uma consequência da relação multiplicativa exata e da lista completa da seção 2.

## 4. Índice de Sinnott e base integral

A AH.7.429 estabeleceu \(h(K^+)=1\) e, pela fórmula de índice de Sinnott para o condutor 15, que
\[
[E(K^+):C(K^+)]=1.
\]
Portanto \(E(K^+)=C(K^+)\). Combinando com a seção 3:
\[
E(K^+)=\langle-1,\eta_2,\eta_4,u_5\rangle.
\]
A AH.7.435 provou que as três unidades \(\eta_2,\eta_4,u_5\) são multiplicativamente independentes. Como \(K^+\) é totalmente real de grau 4, o teorema de Dirichlet dá
\[
E(K^+)\cong\{\pm1\}\times\mathbb Z^3.
\]
Assim, a independência das três unidades, junto com a geração integral do grupo completo e a torção \(\{\pm1\}\), prova que
\[
\boxed{E(K^+)=\{\pm1\}\times
\langle\eta_2,\eta_4,u_5\rangle,}
\]
e \((\eta_2,\eta_4,u_5)\) é uma **base integral do grupo de unidades módulo torção**. O índice do subgrupo gerado pelas três unidades no quociente \(E(K^+)/\{\pm1\}\) é exatamente 1.

## 5. Limites: base de unidades não é ainda base de Wh(C15)

A conclusão acima é sobre o grupo de unidades do subcampo real \(K^+\). Ela não afirma que as três unidades, vistas isoladamente, sejam unidades de \(\mathbb Z[C_{15}]\), nem resolve as colagens integrais que ligam o componente trivial e os componentes ciclotômicos.

Em particular, não se pode ler diretamente as coordenadas de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\) apenas a partir de sua avaliação em \(\mathbb Q(\zeta_{15})\). A etapa seguinte deve construir a aplicação de avaliação e controlar o subgrupo de unidades triviais e as congruências de colagem. A classe residual já tem ordem infinita (AH.7.432); aqui apenas fica homologada a base de unidades do campo real.

## 6. Classificação epistemológica

- **Demonstrado:** descrição completa dos geradores circulares por divisores do condutor 15, conforme a definição de Sinnott; relação exata elimina \(\eta_7\).
- **Demonstrado por teorema de índice:** \([E(K^+):C(K^+)]=1\), usando \(h(K^+)=1\) e a fórmula de Sinnott já registrada.
- **Demonstrado por certificação intervalar:** independência de \(\eta_2,\eta_4,u_5\).
- **Conclusão:** essas três unidades formam uma base integral de \(E(K^+)/\{\pm1\}\).
- **Ainda em aberto:** coordenadas da classe residual na estrutura integral de \(\operatorname{Wh}(C_{15})\) e comparação completa dos multiplicadores.
- **CI:** sem nova execução remota nesta etapa; os ingredientes provêm das etapas AH.7.429, 430, 434 e 435.

## 7. Referências

- W. Sinnott, fórmula de índice para unidades circulares; ver R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4: https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html.
- R. Kučera, *Circular units in a cyclotomic field*, para a definição por normas dos divisores do condutor: https://www.avcr.cz/export/sites/avcr.cz/cs/veda-a-vyzkum/.content/dsc/dsc-teze/kucera_teze_dsc.pdf.
- Etapas AH.7.429–430: índice de Sinnott e lista de geradores circulares.
- Etapas AH.7.434–435: relação exata e independência intervalar.

## 8. Encadeamento editorial

Atualiza o capítulo 30: a família \((\eta_2,\eta_4,u_5)\) deixa de ser apenas candidata e passa a ser base integral do grupo de unidades reais módulo \(\{\pm1\}\). A ressalva entre unidades do campo real e coordenadas integrais em \(\operatorname{Wh}(C_{15})\) deve permanecer explícita. Sem alegação de originalidade ou prioridade.


## Nota de auditoria e correção — AH.7.443-C15

A afirmação de que ((\eta_2,\eta_4,u_5)) é base integral de (E(K^+)/\{\pm1\}) estava incorreta. A lista de geradores circulares reais deve usar as unidades normalizadas (\xi_a=\zeta_{30}^{1-a}(1-\zeta_{15}^a)/(1-\zeta_{15})), para (a=2,4,7). Elas satisfazem (\xi_2^2=\eta_2), (\xi_4^2=\eta_4), (\xi_7^2=\eta_7), e (\xi_4u_5^2=\xi_2\xi_7). A base integral corrigida é ((\xi_2,\xi_4,u_5)); a família antiga tem índice 4. A aplicação do índice de Sinnott permanece válida para o grupo circular completo, mas a geração por (-1,\eta_2,\eta_4,u_5\) não era a lista completa. Ver AH.7.443-C15.
