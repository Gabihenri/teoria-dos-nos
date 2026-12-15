# Etapa 535 — resíduo local da extensão central — 15/12/2026

## Pergunta

Para \(\Delta\ge6\), as etapas 533–534 identificaram \(\Delta\) e \(|p|\) como invariantes necessários de isomorfismo. Esta etapa investiga se esses dois parâmetros capturam toda a informação da extensão central infinita.

## Apresentação e resíduo

Escreva
\[
s=\operatorname{sgn}(p-6q),\qquad \Delta=|p-6q|.
\]
Na apresentação da etapa 530, a extensão pode ser escrita com
\[
x_1^2=h,\qquad x_2^3=h^{-1},\qquad
x_3^\Delta=h^{sq},
\]
com \(h\) central infinito quando \(\Delta\ge6\).

Se substituímos o levantamento \(x_3\) por \(x_3'=h^k x_3\), então
\[
(x_3')^\Delta=h^{k\Delta}x_3^\Delta
=h^{sq+k\Delta}.
\]
Logo a classe
\[
c=sq\pmod\Delta
\]
não depende da escolha do levantamento de \(x_3\), mantendo fixado o gerador \(h\) da fibra. Se trocamos \(h\) por \(h^{-1}\), o resíduo muda para \(-c\). Assim, uma primeira quantidade candidata, independente da orientação escolhida para a fibra, é a órbita \(\{c,-c\}\) em \((\mathbb Z/\Delta)^\times\).

A primitividade de \((p,q)\) implica \(\gcd(q,\Delta)=1\), pois
\[
\gcd(q,\Delta)=\gcd(q,p-6q)=\gcd(q,p)=1.
\]
Portanto \(c\) é sempre uma unidade módulo \(\Delta\).

## Contraexemplo candidato à suficiência de \((\Delta,|p|)\)

Considere
\[
(p,q)=(3,-1),\qquad (p',q')=(3,2).
\]
Ambas as inclinações são primitivas e
\[
|p-6q|=|3+6|=9,\qquad
|p'-6q'|=|3-12|=9.
\]
Além disso, \(|p|=|p'|=3\). Entretanto,
\[
s=+1,\quad sq\equiv-1\equiv8\pmod9
\]
no primeiro caso, enquanto
\[
s'=-1,\quad s'q'=-2\equiv7\pmod9
\]
no segundo. As órbitas por inversão de fibra são
\[
\{8,1\}\quad\text{e}\quad\{7,2\}\pmod9,
\]
que são distintas.

Isso demonstra que os dados da apresentação não se reduzem, por simples mudança de levantamento e inversão da fibra, ao par \((\Delta,|p|)\).

## Limite lógico: ainda não é um contraexemplo de isomorfismo

O cálculo acima **não prova** que os dois grupos sejam não isomorfos. Um isomorfismo abstrato do grupo total induz um automorfismo do quociente triangular e pode alterar a escolha dos geradores elípticos. Para promover \(c\) a invariante de isomorfismo, precisamos provar que a ação de
\[
\operatorname{Aut}\bigl(\Gamma(2,3,\Delta)\bigr)
\]
sobre a classe local de ordem \(\Delta\) só permite as identificações já consideradas (ou calcular explicitamente a órbita completa).

Em particular, não se deve presumir que todo automorfismo abstrato do grupo triangular preserve cada gerador \(x_3\) até conjugação e inversão sem uma demonstração. Essa é a lacuna matemática que passa a orientar a próxima etapa.

## Resultado desta etapa

1. O resíduo local \(sq\bmod\Delta\) está bem definido sob mudança do levantamento \(x_3\mapsto h^k x_3\).
2. A inversão do gerador central envia \(c\) a \(-c\).
3. Existem inclinações primitivas com o mesmo \((\Delta,|p|)\), mas com resíduos não relacionados por essas operações elementares: \((3,-1)\) e \((3,2)\), para \(\Delta=9\).
4. A suficiência de \((\Delta,|p|)\) fica suspensa até calcular a ação completa dos automorfismos da base.

## Verificação computacional

O verificador enumera inclinações primitivas para \(\Delta\) e \(|p|\) em faixas finitas, calcula \(s\), \(q\) e \(c=sq\bmod\Delta\), e confirma o exemplo \(\Delta=9, |p|=3\). Também verifica a invariância do resíduo sob a alteração de levantamento, que é uma identidade algébrica.

O script não calcula \(\operatorname{Aut}(\Gamma)\), não classifica extensões e não certifica não-isomorfismo de grupos. A conclusão é deliberadamente limitada à existência de um candidato a invariante adicional.

## Próxima questão

Determinar a ação de automorfismos do grupo triangular orientado \(\Gamma(2,3,\Delta)\) sobre os geradores elípticos e sobre \(H^2(\Gamma;\mathbb Z)\), distinguindo automorfismos induzidos por homeomorfismos que preservam ou invertem a orientação do orbifold.

## Dependências

- Etapa 525: apresentação de cirurgia e grupo triangular.
- Etapa 530: apresentação central com \(x_3^\Delta=h^{sq}\).
- Etapa 534: invariantes necessários no regime não esférico.

## Homologação

CI aprovada nas execuções `49614146256` e `49614139841`; job `verify` concluído com `success`.
