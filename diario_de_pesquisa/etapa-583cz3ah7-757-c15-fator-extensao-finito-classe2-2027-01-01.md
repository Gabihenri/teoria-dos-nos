# AH.7.757-C15 — fator de extensão em um quociente de classe 2

**Data:** 2027-01-01  
****Estado:** homologada por CI dedicada corrigida (run `53126284709`; job `verify` e etapa `Verify finite extension factor set` concluídos com sucesso). A primeira execução falhou por captura tardia de variáveis na closure e foi corrigida.ndente.

Foi construído um modelo finito explícito de classe 2 com elementos
\((u,z)\in V\times Z\), onde \(V=\mathbb F_2^3\) e
\(Z=\mathbb F_2^4\), e produto
\[
(u,z)(v,w)=(u+v,z+w+f(u,v)).
\]
A forma bilinear \(f\) foi escolhida para que os quadrados sejam
a aplicação \(q\) da AH.751 e os comutadores reproduzam \(\beta\).

Para cada isometria levantável \((A,B)\), enumeram-se mapas centrais
\(C(t,f)=(Bt+Ff,Uf)\) que preservam os quadrados. A correção
quadrática \(h\) é construída a partir da diferença
\[
\delta(e_i,e_j)=f(Ae_i,Ae_j)+C f(e_i,e_j),
\]
e o levantamento candidato é
\((u,z)\mapsto(Au,Cz+h(u))\).

O verificador testa diretamente, para todos os elementos do grupo
finito, que cada mapa candidato preserva a multiplicação. Em seguida,
escolhe um levantamento canônico para cada elemento de G e calcula
os defeitos de composição entre pares, comparando
\(s(g)s(h)\) com \(s(gh)\).

## Interpretação e limites

Um defeito não trivial para a seção escolhida não prova, sozinho,
que a extensão não cinde: outra escolha de levantamentos, modificada
por elementos do núcleo, pode alterar o fator de extensão. A
conclusão exige resolver as equações de correção simultaneamente.

Além disso, o modelo é um quociente finito de classe 2 construído
dos dados \((V,T,\beta,q)\). Mesmo uma cisão ou não cisão aqui
não resolve automaticamente a extensão integral
\(1\to K\to\operatorname{Aut}(N_v)\to G\to1\).

Verificador: `verificadores/ah7757_c15_finite_extension_factor_set.py`.
Workflow: `.github/workflows/ah7757-c15-finite-extension-factor-set.yml`.
