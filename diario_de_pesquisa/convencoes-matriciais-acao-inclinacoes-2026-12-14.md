# Auditoria das convenções matriciais — 14/12/2026

**Autor:** Leandro Sabino dos Santos

A fonte primária escreve \(A_{\rm KWZ}=[[q,r],[p,s]]\), com \(qs-pr=1\), e sua ação na inclinação é \(x\mapsto(p+sx)/(q+rx)\). Na convenção Möbius usual, a matriz equivalente é \(M=[[s,p],[r,q]]\).

Logo, o gerador que fixa 0 e envia \(1/(2n)\) a \(1/(2n+2)\) aparece como
\(A_{\rm KWZ}=[[1,2],[0,1]]\) na fonte e como \(M=[[1,0],[2,1]]\) na convenção Möbius usual.

A fórmula do Fundamento XXII está correta na convenção Möbius usual; este registro evita confusão ao comparar com a notação do artigo. O cálculo da ação sobre \(s_{2n}(0)\) continua pendente.


## Correção de convenção — revisão posterior

A matriz da Definição 2.4 é diretamente a matriz linear que atua nos vetores coluna do recobrimento: \(A=[[q,r],[p,s]]\), \((x',y')^T=A(x,y)^T\). A inclinação \(u=y/x\) transforma-se em \((p+su)/(q+ru)\). Portanto, a conversão anteriormente anotada para \([[s,p],[r,q]]\) estava incorreta e foi revogada no Fundamento XXIII. O gerador é diretamente \([[1,2],[0,1]]\), cuja ação é a cisalha \((x,y)\mapsto(x+2y,y)\). A fórmula para \(1/(2n)\mapsto1/(2n+2)\) permanece correta. Ainda não se conclui a invariância da curva especial: é preciso aplicar a cisalha à curva imersa completa e comparar no quociente, incluindo bigraduação.
