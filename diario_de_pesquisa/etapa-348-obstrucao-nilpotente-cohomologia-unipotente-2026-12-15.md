# Etapa 348 — Obstrução nilpotente e cohomologia de grupos unipotentes — 15/12/2026

## Pergunta

Depois de obter \(H^1(C_3,K_{\mathrm{ab}})=0\), pode uma classe não trivial de \(H^1(C_3,K)\) sobreviver em algum quociente nilpotente de \(K\)?

A resposta é negativa para quocientes nilpotentes unipotentes sobre \(\mathbb Q\). Isso fornece uma obstrução estrutural: qualquer classe que exista no grupo discreto \(K\) será invisível em todos esses alvos.

## Lema — vanishing em grupos nilpotentes unipotentes

Seja \(U\) um grupo nilpotente, uniquely divisible, com ação de um grupo finito \(F\). Então
\[
H^1(F,U)=\{1\}.
\]

Aqui, uniquely divisible significa que para todo \(u\in U\) e todo inteiro \(n\ne0\), existe um único \(v\in U\) com \(v^n=u\). Em grupos nilpotentes desse tipo, os fatores centrais sucessivos são espaços vetoriais sobre \(\mathbb Q\).

### Prova por indução na classe nilpotente

Se \(U\) é abeliano, escrevemos sua operação aditivamente. Para um cociclo \(f:F\to U\), a identidade
\[
f(st)=f(s)+s f(t)
\]
e a soma sobre \(s\in F\) dão, com \(S=\sum_{s\in F}f(s)\),
\[
S=|F|f(t)+tS.
\]
Logo
\[
f(t)=t(-S/|F|)-(-S/|F|),
\]
portanto \(f\) é um cobordo.

Para classe nilpotente maior, tome o centro \(Z(U)\), que é característico e \(F\)-invariante. A imagem de um cociclo em \(U/Z(U)\) é trivial por hipótese de indução. Conjugando o cociclo por um levantamento do elemento que trivializa essa imagem, podemos supor que seus valores pertencem a \(Z(U)\). O caso abeliano, aplicado ao centro, mostra que esse cociclo também é um cobordo. Portanto \(H^1(F,U)\) é trivial.

## Aplicação aos quocientes de Malcev

Se \(K\) admite uma torre de quocientes nilpotentes uniquely divisible, compatível com \(\sigma\), então a imagem de toda classe em cada um desses quocientes é trivial:
\[
H^1(C_3,U_n)=1.
\]

Em particular, a classe de um cociclo de \(K\) não pode ser detectada por um quociente nilpotente racional desse tipo. A Etapa 347 é o primeiro nível dessa obstrução, na abelianização integral.

## Limite lógico essencial

Não se conclui que \(H^1(C_3,K)=1\). Trivialidade em todos os quocientes nilpotentes não implica, sem hipóteses adicionais, trivialidade no grupo discreto original. Também não basta a residual nilpotência isoladamente: seria necessário controlar o levantamento compatível dos conjugadores torcidos ou provar injetividade do mapa de cohomologia para a completude considerada.

Assim, a estratégia de enumerar apenas quocientes nilpotentes não pode, por si só, classificar a cohomologia não abeliana de \(K\). Precisamos buscar informação não nilpotente, por exemplo em quocientes finitos não nilpotentes, ou provar uma propriedade de separação/cohomologia específica para este grupo.

## Próximas verificações

1. Investigar se \(K\) é residualmente nilpotente ou residualmente torsion-free nilpotent; não assumir essa propriedade a partir de hiperbolicidade ou de uma apresentação de link.
2. Construir quocientes finitos \(\sigma\)-equivariantes não nilpotentes de \(K\), com mapas e relações certificados.
3. Calcular \(H^1(C_3,Q)\) nesses quocientes e comparar as imagens de cociclos concretos.
4. Estudar o mapa \(H^1(C_3,K)\to H^1(C_3,\widehat K)\), sem presumir que seja injetivo.

**Classificação:** lema geral provado para grupos nilpotentes uniquely divisible; aplicação ao sistema de quocientes de \(K\) é condicional à construção e à compatibilidade dessa torre. Nenhuma conclusão de trivialidade de \(H^1(C_3,K)\) é afirmada.
