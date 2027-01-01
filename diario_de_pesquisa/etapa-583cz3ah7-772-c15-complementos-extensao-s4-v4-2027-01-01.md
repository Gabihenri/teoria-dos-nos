# AH.7.772-C15 — complementos da extensão S4 por V4

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53129378325`; job `verify`, etapa `Verify complements of V4`, sucesso). A primeira execução reforçada falhou por referência prematura à identidade; a posição da auditoria foi corrigida e a execução seguinte passou.

Nos casos residuais não triviais, temos a extensão finita
\[
1\to V_4\to G\cong S_4\to S_3\to1.
\]
A etapa enumera todos os subgrupos de ordem seis de G que intersectam
V4 trivialmente e cuja imagem no quociente é todo S3. Esses são
precisamente os complementos de V4.

A previsão estrutural é que existam exatamente quatro complementos,
todos conjugados entre si por V4. A ação de conjugação de V4 sobre
esse conjunto deve ser simplesmente transitiva: cada complemento
tem estabilizador trivial em V4. Isso certifica que a extensão é
cindida e que a classe de extensão em H²(S3,V4), para a ação natural,
é a classe nula.

A conclusão é específica da extensão finita auxiliar. Não implica
cisão da extensão integral envolvendo o núcleo C0 ou Gamma(2).

O verificador enumera os subconjuntos de seis elementos, testa
fechamento, interseção com V4, sobrejetividade no quociente,
transitividade da conjugação e estabilizadores.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
