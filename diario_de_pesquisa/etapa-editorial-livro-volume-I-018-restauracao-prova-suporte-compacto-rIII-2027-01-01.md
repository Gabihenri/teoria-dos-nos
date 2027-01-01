# Etapa editorial 018 — restauração da prova compactamente suportada de Reidemeister III

**Data:** 01/01/2027  
**Escopo:** Livro Volume I, capítulo 33; Teoria dos Nós exclusivamente.  
**Estado:** correção documental enviada; aguarda execução verificável da CI de publicação.

## Auditoria

A leitura integral do Capítulo 33 revelou uma inconsistência editorial: o corpo do texto ainda apresentava a antiga lista de limitações, dizendo que a construção compactamente suportada precisava ser feita, enquanto a seção de verificação já descrevia funções de corte e fluxo compacto-suportado. A afirmação de que a prova estava no capítulo não correspondia ao corpo efetivamente publicado.

## Correção

A seção 33.5 foi substituída pela construção completa:
\[
V(x,y,z)=\eta(x)\rho(y)\zeta(z)\frac{z(z-1)}2\,\partial_y.
\]
As funções de corte foram definidas explicitamente; o suporte está contido em
\[
K=[-3/2,3/2]\times[-2,2]\times[-2,2].
\]
O campo se anula numa vizinhança da fronteira. No sub-tangle \(|x|\leq1/2\), para \(|t|\leq1/4\), os três fios permanecem nas regiões planas dos cortes e o fluxo atua como requerido: A e B ficam fixos e C é transladado em y por t. O fluxo é um difeomorfismo e sua inversa é o fluxo no tempo \(-t\).

A seção 33.6 agora separa corretamente o resultado demonstrado da pendência: a isotopia compactamente suportada vale para o modelo normal-form, mas a correspondência parametrizada com os caminhos específicos do SVG TN-V-008 ainda não foi provada.

## Limites

A correção não reivindica isotopia direta dos poligonais do SVG, não altera a classificação dos movimentos I/II e não resolve a colagem C15 ou \(Wh(C15)\).

## Arquivo

- docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md
