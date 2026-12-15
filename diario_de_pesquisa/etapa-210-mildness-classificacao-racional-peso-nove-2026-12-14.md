# Etapa 210 — Mildness dos Borromeanos e classificação racional do peso nove — 14/12/2026

## 1. Resultado estrutural encontrado na literatura

Suciu e Wang, *Cup products, lower central series, and holonomy Lie algebras*, Journal of Pure and Applied Algebra 223 (2019), Exemplo 7.7, registram que o grupo dos anéis borromeanos admite apresentação com três geradores e dois relatores:
\[
G=\langle x,y,z\mid r_1,r_2\rangle,\qquad
r_1=[x,[y,z]],\quad r_2=[z,[y,x]],
\]
e afirmam que essa apresentação satisfaz o critério de mildness de Anick. Pelo Teorema 7.2 do mesmo trabalho, uma apresentação mild identifica a álgebra de Lie associada à série central descendente, sobre \(\mathbb Q\), com o quociente da álgebra de Lie livre pelo ideal dos termos iniciais dos relatores.

Referência bibliográfica:
- A. I. Suciu e H. Wang, *Cup products, lower central series, and holonomy Lie algebras*, J. Pure Appl. Algebra 223 (2019), 3359–3385, DOI: 10.1016/j.jpaa.2018.11.006; preprint arXiv:1701.07768, em especial Teorema 7.2 e Exemplo 7.7.
- D. J. Anick, *Inert sets and the Lie algebra associated to a group*, J. Algebra 111 (1987), 154–165.
- J. P. Labute, *The determination of the Lie algebra associated to the lower central series of a group*, Trans. Amer. Math. Soc. 288 (1985), 51–57.

## 2. Verificação explícita do critério de Anick

A convenção de comutador adotada é \([a,b]=ab-ba\). Pela identidade de Jacobi:
\[
[x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0.
\]
Logo:
\[
[z,[y,x]]=[x,[y,z]]+[y,[z,x]].
\]
Podemos, portanto, trocar a base dos dois relatores iniciais por:
\[
\rho_1=[x,[y,z]],\qquad \sigma_2=[y,[z,x]],
\]
sem alterar o ideal gerado; a transformação da base é invertível sobre \(\mathbb Q\).

Na álgebra associativa livre, as expansões são:
\[
\rho_1=xyz-xzy-yzx+zyx,
\]
\[
\sigma_2=yzx-yxz-zxy+xzy.
\]
Com ordem lexicográfica \(x>y>z\), as palavras líderes são:
\[
w_1=xyz,\qquad w_2=xzy.
\]
Nenhuma é subpalavra da outra. Também não há sobreposição própria entre sufixos e prefixos: os sufixos não vazios de \(xyz\) são \(z,yz\), e os de \(xzy\) são \(y,zy\); nenhum coincide com prefixo não vazio de \(xyz\) ou \(xzy\). Assim, \(\{xyz,xzy\}\) é combinatoriamente livre. Pelo critério de Anick, a sequência é fortemente livre, confirmando diretamente a mildness racional mencionada no Exemplo 7.7 de Suciu–Wang.

## 3. Série de Hilbert

São três geradores de grau um e dois relatores iniciais de grau três. A condição mild fornece:
\[
H_{U(\mathfrak g)}(t)=\frac{1}{1-3t+2t^3},
\]
onde \(\mathfrak g=\operatorname{gr}(G)\otimes\mathbb Q\).

A expansão até grau nove é:
\[
H(t)=1+3t+9t^2+25t^3+69t^4+189t^5
+517t^6+1413t^7+3861t^8+10549t^9+O(t^{10}).
\]

Pelo teorema de Poincaré–Birkhoff–Witt:
\[
H(t)=\prod_{n\ge1}(1-t^n)^{-\phi_n},
\qquad \phi_n=\dim_{\mathbb Q}\mathfrak g_n.
\]
Definindo \(c_n=n[t^n]\log H(t)\), obtemos:
\[
(c_1,\ldots,c_9)=(3,9,21,57,153,417,1137,3105,8481).
\]
A inversão de Möbius dá:
\[
\phi_n=\frac1n\sum_{d\mid n}\mu(n/d)c_d.
\]
Em particular, como os divisores de 9 são 1, 3 e 9:
\[
\phi_9=\frac{c_9-c_3}{9}
=\frac{8481-21}{9}
=\boxed{940}.
\]

## 4. Comparação com a álgebra de Lie livre

A fórmula de Witt fornece \(\dim L_n(3)\). Comparando com \(\phi_n\), obtemos:

| Grau \(n\) | \(\dim L_n(3)\) | \(\dim \mathfrak g_n\) | Dimensão do ideal |
|---:|---:|---:|---:|
| 3 | 8 | 6 | 2 |
| 4 | 18 | 12 | 6 |
| 5 | 48 | 30 | 18 |
| 6 | 116 | 65 | 51 |
| 7 | 312 | 162 | 150 |
| 8 | 810 | 381 | 429 |
| 9 | 2184 | 940 | 1244 |

O valor 1244 coincide exatamente com o posto racional dos 1944 levantamentos explícitos auditados nas Etapas 207–209. A coincidência agora tem explicação estrutural: a apresentação mild fornece o limite superior e a identificação da álgebra graduada; os levantamentos fornecem uma família explícita com a dimensão correspondente.

## 5. Conclusão matemática da etapa

Fica estabelecido, sobre \(\mathbb Q\):
\[
\boxed{\dim_{\mathbb Q}(G_9/G_{10}\otimes\mathbb Q)=940.}
\]
Equivalentemente:
\[
\boxed{\dim_{\mathbb Q}(J_9\cap L_9)=1244.}
\]
A classificação racional do peso nove está fechada. Não é necessário obter o posto racional da matriz bilateral de 21324 colunas para esse fim.

**Limite importante:** isso determina o posto abeliano de \(G_9/G_{10}\), mas não demonstra que o grupo abeliano é livre de torção. A estrutura integral e a eventual torção continuam em aberto. A conclusão de mildness citada é racional; não se deve promovê-la automaticamente a uma afirmação integral.

## 6. Reprodutibilidade

O script \`scripts/borromean_g9_mild_hilbert_audit.py\`:
- verifica as palavras líderes \(xyz\) e \(xzy\);
- testa ausência de inclusão e sobreposição;
- calcula a série de Hilbert com frações exatas;
- aplica PBW e inversão de Möbius;
- confirma \(\phi_9=940\) e a dimensão 1244 do ideal em grau nove.

A aritmética exata do script foi executada no ambiente Python e os valores acima foram conferidos.

## 7. Próxima etapa

Etapa 211 — auditoria integral: determinar se \(G_9/G_{10}\) é livre de torção e, se não, calcular seus fatores de Smith. Também revisar a passagem entre a apresentação Wirtinger de três relatores usada nos cálculos anteriores e a apresentação mild de dois relatores, documentando a transformação de apresentações sem confundir equivalência racional com equivalência integral.
