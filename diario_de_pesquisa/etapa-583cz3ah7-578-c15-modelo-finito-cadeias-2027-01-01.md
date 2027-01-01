# AH.7.578-C15 — auditoria estrutural para modelo finito de cadeias

**Data:** 01/01/2027

## Objetivo

Determinar o quadro homológico correto para construir um modelo finito até grau quatro para os grupos cristalográficos \(\Gamma\) dos modelos M1–M3.

## Dados exatos

Temos a extensão
\[
1\longrightarrow \mathbb Z^4\longrightarrow\Gamma
\longrightarrow C_2\longrightarrow1,
\]
com ação linear \(H\) e levantamento afim \(x\mapsto Hx+a/2\), cujo quadrado é a translação \(T_a\). Os verificadores anteriores confirmam \(H^2=I\) e \(Ha=a\) nos três modelos.

A sequência espectral de Lyndon–Hochschild–Serre tem página
\[
E_2^{p,q}=H^p(C_2;H^q(\mathbb Z^4;\mathbb F_2)),
\qquad
H^q(\mathbb Z^4;\mathbb F_2)\cong
\Lambda^q(H^1(\mathbb Z^4;\mathbb F_2)).
\]
A ação de \(C_2\) nessa álgebra exterior é induzida por \(H\bmod 2\).

## Limite essencial

A página \(E_2\), isoladamente, não fornece o complexo de cadeias global nem determina todos os diferenciais, extensões aditivas e produtos. A extensão não cindida — codificada pelo levantamento afim e pela classe de fator — não pode ser descartada. Tampouco é válido tomar simplesmente o produto tensorial de resoluções periódicas como se a extensão fosse trivial.

## Construção exigida

Um modelo finito certificado deverá conter:

1. uma resolução torcida ou um complexo celular finito equivariantemente construído para a ação afim no toro;
2. diferenciais explícitos até grau quatro e verificação \(d_{n-1}d_n=0\);
3. mapas de comparação de cadeias com o bar normalizado, com homotopias quando necessárias;
4. bases de ciclos e fronteiras sobre \(\mathbb F_2\);
5. avaliação dos cociclos de AH.572 nos ciclos de grau três.

## Estado

Esta etapa é uma auditoria estrutural, não a construção da resolução. O verificador apenas confere os dados da extensão e registra corretamente a página \(E_2\). Não calcula \(H_3\), não fornece matriz de \(Sq^1\), nem homologa coordenadas explícitas.

Próxima etapa: AH.579 — estudar uma triangulação celular finita compatível com a involução afim livre no toro e extrair um complexo de cadeias computável.
