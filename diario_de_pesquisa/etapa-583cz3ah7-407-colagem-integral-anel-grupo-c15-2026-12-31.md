# Etapa 583-CZ.3-AH.7.407 — quadrado de colagem integral de Z[C15]

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Escopo e não repetição

Partimos das avaliações ciclotômicas e da unidade integral de (F_3^{(4)}), já estabelecidas nas etapas 405–406. Não recalculamos o inverso de (F_3), nem repetimos as normas. O objetivo novo é determinar como as quatro componentes racionais se colam no anel integral
[
R=mathbb Z[t]/(t^{15}-1).
]

## 2. Lema de colagem

Para polinômios mônicos (f,ginmathbb Z[t]) sem fator comum em (mathbb Q[t]), vale ((f)cap(g)=(fg)). Portanto o mapa natural induz a identificação
[
mathbb Z[t]/(fg);cong;
{(u,v)inmathbb Z[t]/(f)	imesmathbb Z[t]/(g):
uequiv vpmod{(f,g)}}.
]
A congruência é entendida no anel quociente (mathbb Z[t]/(f,g)). Esta é a forma de produto fibrado (pullback), não o teorema chinês dos restos coprimos.

## 3. Primeira colagem: condutores {1,5} e {3,15}

Tomamos
[
f=t^5-1,qquad g=Phi_3(t)Phi_{15}(t),
]
de modo que (fg=t^{15}-1). A redução exata dá
[
g(t)equiv 3pmod{t^5-1}.
]
Consequentemente,
[
mathbb Z[t]/(f,g)cong
mathbb Z[t]/(t^5-1,3)
cong(mathbb Z/3mathbb Z)^5
]
como grupo aditivo (e como anel, com a relação (t^5=1)). O resultante correspondente é (3^5=243), confirmando a ordem do quociente.

Assim, (R) é o pullback de
[
A=mathbb Z[t]/(t^5-1)
quad	ext{e}quad
B=mathbb Z[t]/(Phi_3Phi_{15})
]
sobre esse anel de colagem de característica 3.

## 4. Segunda colagem do bloco A

A fatoração (t^5-1=(t-1)Phi_5(t)) produz
[
Acong
{(x_1,x_5)inmathbb Z	imesmathbb Z[zeta_5]:
x_1equiv x_5pmod 5}.
]
Com efeito, (Phi_5(1)=5), logo o anel de colagem é (mathbb Z/5mathbb Z). Aqui a congruência significa avaliar a componente ciclotômica em (t=1), módulo 5.

## 5. Segunda colagem do bloco B

Também
[
Bcong
{(x_3,x_{15})inmathbb Z[zeta_3]	imes
mathbb Z[zeta_{15}]:
x_3equiv x_{15}pmod{(Phi_3,Phi_{15})}}.
]
A redução de (Phi_{15}) módulo (Phi_3=t^2+t+1) é (-5t). Como (t) é unidade nesse quociente, o ideal de colagem é ((5)), e
[
mathbb Z[t]/(Phi_3,Phi_{15})
cong mathbb Z[zeta_3]/(5)
cong(mathbb Z/5mathbb Z)^2
]
como grupo aditivo. O resultante é (25).

## 6. Estrutura obtida

A ordem integral (R) pode, portanto, ser descrita por uma árvore de dois níveis de produtos fibrados:
- colagem de (1) com (5) sobre (mathbb Z/5);
- colagem de (3) com (15) sobre ((mathbb Z/5)^2);
- colagem dos dois blocos ({1,5}) e ({3,15}) sobre ((mathbb Z/3)^5).

Isto explicita as congruências integrais que faltavam na decomposição racional da etapa 406. Em particular, a decomposição racional em quatro corpos não é uma decomposição integral em produto direto.

## 7. Limite K-teórico

A descrição do anel como pullback não calcula automaticamente (K_1(R)) nem (operatorname{Wh}(C_{15})). Para obter a classe de (F_3^{(4)}), ainda é necessário acompanhar a unidade e suas compatibilidades nos três anéis de colagem, e aplicar uma sequência de Mayer–Vietoris apropriada, incluindo os termos de (K_0) e os possíveis termos de Nil/obstruções pertinentes. Não identificamos esses termos como nulos sem demonstração ou referência específica.

Logo, esta etapa **não** atribui coordenadas a ([F_3]) em (operatorname{Wh}(C_{15})), nem conclui se a classe é trivial. O resultado demonstrado é a estrutura explícita dos anéis de colagem e seus quocientes finitos.

## 8. Verificação computacional

As reduções polinomiais e os resultantes foram obtidos por aritmética simbólica exata:
[
operatorname{Res}(t^5-1,Phi_3Phi_{15})=243,quad
operatorname{Res}(t-1,Phi_5)=5,quad
operatorname{Res}(Phi_3,Phi_{15})=25.
]
A redução (Phi_3Phi_{15}equiv3pmod{t^5-1}) e (Phi_{15}equiv-5tpmod{Phi_3}) também foi verificada exatamente. Não houve execução de CI remota.

## 9. Próximo passo

Construir um verificador reprodutível para os três pullbacks e, em seguida, formular com precisão a sequência K-teórica aplicável aos pullbacks envolvidos. A etapa seguinte deverá decidir quais termos de (K)-teoria relativos realmente contribuem antes de tentar extrair a classe de Whitehead.
