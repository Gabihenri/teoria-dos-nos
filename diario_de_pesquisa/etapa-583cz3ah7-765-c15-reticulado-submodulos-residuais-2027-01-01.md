# AH.7.765-C15 — reticulado de submódulos invariantes

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53127794025`; job `verify` e etapa `Verify residual module decomposition` concluídos com sucesso).

A partir da decomposição \(R\cong\mathbf1\oplus V_{nat}\) da AH.764,
a etapa enumera todos os subgrupos aditivos de R que são invariantes
sob a imagem residual de S3. Nos casos não triviais, o resultado
esperado e testado é:

- dimensão 0: apenas o submódulo nulo;
- dimensão 1: apenas a reta fixa;
- dimensão 2: apenas o complemento natural;
- dimensão 3: o módulo total.

A reta fixa e o plano natural têm interseção trivial e soma R.
Portanto, o reticulado de submódulos invariantes tem exatamente
quatro elementos e confirma a decomposição como soma direta, sem
outros submódulos próprios invariantes.

Nos casos M2/M3 com k=1, R é trivial porque C0/Gamma(2) é trivial;
a enumeração não é aplicada como se houvesse uma representação
tridimensional não trivial.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
