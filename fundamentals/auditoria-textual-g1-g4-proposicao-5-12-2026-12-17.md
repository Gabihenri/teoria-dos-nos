# Auditoria textual de G1 e G4 — Proposition 5.12

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, HTML oficial, seção 5.6, linhas 1150–1371; em especial G1, linhas 1242–1312, e G4, linhas 1350–1356.

## 1. O que o texto primário efetivamente afirma

A Proposição 5.12 separa o pacote geométrico em G0–G8. G1 é responsável pelas reduções diretas dos estados controlados não excepcionais; G4 é responsável por recuperar o cubo de twist residual ordinário. Isso é importante: o estado bloqueado usado na auditoria do operador não depende da conversão excepcional G2, mas depende das reduções diretas G1 e da identificação G4/C4.

### G1: partição dos doze estados diretamente redutíveis

O texto agrupa os estados em três padrões, cada um com quatro escolhas de sinais no bloco residual \(Z\):

1. \(y_0=-y'_0\) e \(y_{L+1}=y'_{L+1}\);
2. \(y_0=y'_0\) e \(y_{L+1}=-y'_{L+1}\);
3. \(y_0=-y'_0\) e \(y_{L+1}=-y'_{L+1}\).

A contagem é \(4+4+4=12\) configurações de clasp. Nos dois primeiros padrões, a prova textual diz que um RII remove o clasp cancelável e uma sequência de R1 remove os kinks do bloco residual; ficam no máximo dois crossings de clasp e, no máximo, uma componente adicional de máquina. No terceiro padrão, dois RII removem os dois clasps e os R1 deixam no máximo uma componente adicional de máquina, sem crossings de clasp restantes.

Para host com \(n\) crossings e \(\ell\) componentes, a contagem conservadora para os dois primeiros padrões é \(n+1\) crossings e \(\ell+2\) componentes: o crossing-semente foi suavizado, podem restar dois crossings de clasp, e pode surgir uma componente de máquina disjunta. O cap JVP correspondente é
\[
3(n+1)+(\ell+2)-1=3n+\ell+4.
\]
Para \(n=3,\ell=1\), resulta 14. O terceiro padrão tem bound não maior. Esse é o teto 14 usado no termo \(C\) do ataque algébrico, antes dos fatores \(x^{\pm4}\), que elevam o teto para no máximo 18.

**Limite da verificação nesta etapa:** a página HTML apresenta as três figuras de redução como imagens sem conteúdo vetorial/textual legível no extrator. O texto confirma a classificação e a sequência de movimentos alegada, mas não basta para verificar que cada bigon RII está vazio, que as orientações dos ramos são compatíveis, nem que todos os kinks R1 aparecem para cada atribuição \(Z\). Não foi feita aqui uma reconstrução independente dos doze diagramas a partir dos pixels do PDF. Assim, os bounds acima são consequências corretas da descrição textual *se* as isotopias locais desenhadas forem válidas; não são uma certificação geométrica independente de G1.

## 2. G4: o que precisa ser identificado

O texto diz que o estado residual é obtido suavizando um crossing de cada clasp, \(y_0=0,y_{L+1}=0\), e que o diagrama resultante se reduz a um twist anti-paralelo ordinário plantado no lugar do crossing-semente original. A equivalência é declarada relativa ao exterior do disco de plantio.

Isso é precisamente a identificação C4 usada na equação do estado bloqueado. Para usá-la no operador, não basta igualdade de polinômios após um fechamento: é necessária isotopia do tangle dentro do disco, fixa na fronteira, preservando a orientação induzida nos quatro portos. A figura G4 é, portanto, a evidência geométrica decisiva para transportar \(R_m\) sem uma alteração de convenção ou fator de normalização.

**Limite da verificação nesta etapa:** a transcrição HTML também não expõe os detalhes da figura G4 nem a sequência de movimentos locais em forma legível. Não há ainda uma tabela própria de portos, rotação dos crossings e setas para o double-smoothing. Logo, a frase do artigo foi localizada e sua função lógica identificada, mas a isotopia relativa à fronteira ainda não foi reconstruída independentemente.

## 3. Consequência para a auditoria do operador

A cadeia algébrica
\[
T_m=C-p^2R_m,\qquad T_{m+1}-T_m=-p^2Dx^{4m}
\]
é exata **condicionalmente** às duas identificações geométricas acima:
- G1 precisa justificar os três estados diretamente reduzidos que entram em \(C\), com o cap 14 para o host trevo;
- G4 precisa identificar o double-smoothing com o twist residual ordinário e sua orientação/fronteira.

O resultado não depende de G2. A objeção à G2 permanece uma linha separada, sobre a identificação do endpoint excepcional no cubo orientado fixo.

## 4. Veredito desta etapa

- **Confirmado no texto primário:** a partição \(4+4+4\) dos doze estados; a sequência de movimentos alegada RII/R1; os bounds combinatórios que levam a 14 para \(n=3,\ell=1\); a função de G4 como identificação do twist residual ordinário.
- **Demonstrado algebricamente:** se G1/G4 valem com essas identificações, o operador bloqueado tem diferença finita não nula e o termo crescente não pode ser cancelado pelo \(C\) com cap 18.
- **Ainda aberto:** reconstruir visualmente, de modo independente, os três filmes de G1 e o double-smoothing G4 com portos, rotações, over/under e orientação; em seguida calcular pelo menos um fechamento fixo como teste necessário de isotopia relativa à fronteira. A transcrição externa anterior é uma fonte de comparação, não substitui essa reconstrução.

Não se declara G1 ou G4 falsa nesta etapa e não se declara refutado o teorema principal de detecção do unknot.
