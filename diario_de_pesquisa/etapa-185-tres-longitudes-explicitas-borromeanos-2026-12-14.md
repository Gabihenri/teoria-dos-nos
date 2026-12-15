# Etapa 185 — As três longitudes explícitas dos borromeanos — 14/12/2026

## 1. Objetivo

Completar a auditoria da Etapa 184: obter as três palavras de longitude preferida no mesmo sistema de rótulos, orientações e convenções, sem inferir palavras por uma simetria visual não documentada.

## 2. Fonte diagramática e convenções

Usamos o Exemplo 3.6 de Jean-Baptiste Meilhan, *Linking number and Milnor invariants*, arXiv:1812.03319, p. 4 do PDF. A fonte apresenta o diagrama dos borromeanos com meridianos principais \(m_1,m_2,m_3\), meridianos auxiliares \(n_1,n_2,n_3\), uma apresentação de Wirtinger com seis geradores e a longitude da terceira componente. Afirma explicitamente que as outras duas longitudes são obtidas por permutação cíclica dos índices, em razão da simetria do enlace.

A nota de rodapé fixa a convenção dos pequenos laços meridianos do desenho: laços baseados no ponto de vista do leitor, descendo ao plano de projeção, enlaçando positivamente o arco e retornando ao ponto-base. Mantemos essa convenção.

A apresentação, em forma de relações de conjugação, é:
\[
\begin{aligned}
n_1&=m_3m_1m_3^{-1},&
n_2&=m_1m_2m_1^{-1},&
n_3&=m_2m_3m_2^{-1},\\
m_2&=n_1^{-1}n_2n_1,&
m_3&=n_2^{-1}n_3n_2,&
m_1&=n_3^{-1}n_1n_3.
\end{aligned}
\]

## 3. As três palavras

Meilhan lê, para a terceira componente,
\[
\lambda_3=m_2^{-1}n_2.
\]
Substituindo \(n_2=m_1m_2m_1^{-1}\):
\[
\boxed{\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.}
\]

A fonte afirma que as outras duas são obtidas por permutação cíclica dos índices. Aplicando \(1\mapsto2\mapsto3\mapsto1\) à expressão de \(\lambda_3\), obtemos:
\[
\boxed{\lambda_1=m_3^{-1}m_2m_3m_2^{-1}.}
\]
Aplicando a permutação uma segunda vez:
\[
\boxed{\lambda_2=m_1^{-1}m_3m_1m_3^{-1}.}
\]

As formas com os arcos auxiliares são:
\[
\lambda_1=m_3^{-1}n_3,\qquad
\lambda_2=m_1^{-1}n_1,\qquad
\lambda_3=m_2^{-1}n_2.
\]
A eliminação de \(n_3\) e \(n_1\) usa \(n_3=m_2m_3m_2^{-1}\) e \(n_1=m_3m_1m_3^{-1}\).

**Status:** são palavras explícitas no sistema diagramático de Meilhan, com a escolha de meridianos e basamento indicada pela fonte. Não afirmamos que permaneçam literalmente iguais sob qualquer outra escolha de caminhos de basamento ou apresentação de Wirtinger.

## 4. Expansões de Magnus

Usamos \(E(m_i)=1+X_i\) e \(E(m_i^{-1})=1-X_i+X_i^2-\cdots\), sem comutar variáveis. As partes homogêneas de grau um são nulas; as partes de grau dois são:
\[
\begin{aligned}
E(\lambda_1)&=1+X_2X_3-X_3X_2+O(3),\\
E(\lambda_2)&=1+X_3X_1-X_1X_3+O(3),\\
E(\lambda_3)&=1+X_1X_2-X_2X_1+O(3).
\end{aligned}
\]
Portanto, os coeficientes cíclicos são \(+1\):
\[
\mu(231)=\mu(312)=\mu(123)=1.
\]
Os coeficientes na ordem inversa são \(-1\), em acordo com o Exemplo 3.6 e com a simetria cíclica dos invariantes de Milnor.

O script scripts/magnus_borromeanos_tres_longitudes.py calcula as três expansões até grau quatro com coeficientes inteiros e verifica o termo constante, a ausência de termos de grau um, os coeficientes de grau dois previstos e a correspondência cíclica. Também compara as partes de grau dois com os comutadores cíclicos.

## 5. Consequência para as relações de peso três

Com \([x,y]=xyx^{-1}y^{-1}\), no quociente \(F/F_3\):
\[
\begin{aligned}
\lambda_1&\equiv[m_2,m_3],\\
\lambda_2&\equiv[m_3,m_1],\\
\lambda_3&\equiv[m_1,m_2].
\end{aligned}
\]
Os relatores líderes de peso três de \([m_i,\lambda_i]\) são:
\[
\begin{aligned}
r_1&=[X_1,[X_2,X_3]],\\
r_2&=[X_2,[X_3,X_1]],\\
r_3&=[X_3,[X_1,X_2]].
\end{aligned}
\]
A identidade de Jacobi fornece \(r_1+r_2+r_3=0\), confirmando a compatibilidade de sinais da Etapa 183.

## 6. Correção do registro anterior

A Etapa 184 deixara em aberto se as palavras completas das três longitudes poderiam ser obtidas a partir de uma apresentação diagramática comum. A leitura do Exemplo 3.6 resolve essa questão: Meilhan fornece a apresentação, a longitude \(\lambda_3\) e declara a obtenção das outras duas por permutação cíclica.

A ressalva correta é: as três palavras estão determinadas no sistema diagramático publicado; mudanças de basamento podem alterar representantes de palavras; a invariância dos coeficientes de Milnor não implica invariância literal das palavras. Não reivindicamos apresentação nova: reproduzimos e verificamos uma construção publicada.

## 7. Conclusão

As três longitudes no sistema adotado são:
\[
\boxed{
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}}
\]
Seus termos principais de Magnus são os três comutadores cíclicos. A Etapa 183 fica sustentada por uma fonte diagramática explícita, não apenas pela simetria abstrata do invariante triplo.

## 8. Referências

- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6, p. 4 do PDF: apresentação de Wirtinger, diagrama rotulado, longitude da terceira componente, permutação cíclica das outras duas e expansão de Magnus. https://arxiv.org/abs/1812.03319
- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. https://doi.org/10.2140/agt.2003.3.557

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 186 — auditar a apresentação de Wirtinger completa por eliminação de geradores: verificar as seis relações, reduzir a apresentação aos três meridianos principais e conferir a compatibilidade das palavras de longitude com as relações restantes, sem confundir a apresentação do grupo com o sistema periférico.


## Errata — relações de Wirtinger

A apresentação exibida no corpo desta etapa foi corrigida após conferência da imagem original do Exemplo 3.6 de Meilhan. As relações corretas são \(m_2=n_1^{-1}n_2n_1\), \(m_3=n_2^{-1}n_3n_2\) e \(m_1=n_3^{-1}n_1n_3\). As três palavras de longitude obtidas por permutação cíclica e a longitude \(\lambda_3=m_2^{-1}n_2\) permanecem inalteradas. Ver Etapa 186 para a eliminação correta e os relatores reduzidos.
