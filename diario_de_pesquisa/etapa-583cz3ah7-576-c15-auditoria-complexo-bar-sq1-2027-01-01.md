# AH.7.576-C15 — auditoria de suficiência do complexo bar para coordenadas de \(Sq^1\)

**Data:** 01/01/2027

## Pergunta

Podemos extrair a matriz de \(Sq^1:H^2(M;\mathbb F_2)\to H^3(M;\mathbb F_2)\) diretamente dos verificadores bar atualmente existentes?

## Auditoria do material disponível

1. AH.567/AH.568/AH.569 fornecem cociclos de grau dois e ciclos bar de grau dois, com pareamento completo para \(H^2(M;\mathbb F_2)\).
2. AH.572 fornece, para cada cociclo \(f\) da base, o cociclo integral de grau três \(B_f=\delta\widetilde f/2\).
3. AH.574 identifica a redução \(B_f\bmod2\) com \(Sq^1[f]\).
4. AH.575 certifica os postos e dimensões dos núcleos: postos 2,1,1 e núcleos 4,3,3.
5. O verificador AH.7516 constrói cadeias normalizadas de grau dois e suas fronteiras. Não fornece uma base de ciclos de grau três nem cocadeias de grau três que detectem a cohomologia.
6. O verificador AH.7568 resolve o pareamento em grau dois; sua matriz não pode ser reutilizada como se fosse um pareamento de grau três.

## Conclusão metodológica

Os dados atuais determinam o posto da matriz de \(Sq^1\), mas não suas entradas. Para calcular as coordenadas, precisamos de uma família finita de 3-ciclos bar que represente uma base de \(H_3(M;\mathbb F_2)\), ou de um complexo celular/resolução finita com mapas de comparação explícitos e verificados até grau três.

A construção deve incluir:
- diferenciais \(d_3\) e \(d_4\) com coeficientes exatos;
- bases de ciclos e fronteiras sobre \(\mathbb F_2\);
- mapas de comparação com o complexo bar normalizado;
- avaliação dos cociclos AH.572 reduzidos módulo dois nos ciclos de grau três;
- redução de posto e cálculo de núcleo por eliminação exata em \(\mathbb F_2\).

## Decisão

Não se publica uma matriz conjectural nem se escolhem coordenadas por conveniência. AH.576 é uma auditoria de suficiência: identifica precisamente a lacuna computacional que separa os resultados dimensionais de AH.575 de uma matriz explícita.

## Próximo passo

AH.577 deve construir ou recuperar um modelo finito de cadeias até grau quatro, com comparação de homologia certificada. Só depois será legítimo calcular a matriz de \(Sq^1\) na base AH.567.

Esta etapa não altera as conclusões sobre Whitehead nem sobre o pareamento torsional.
