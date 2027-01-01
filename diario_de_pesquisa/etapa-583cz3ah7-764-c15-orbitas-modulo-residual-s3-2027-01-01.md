# AH.7.764-C15 — órbitas do módulo residual sob S3

**Data:** 2027-01-01  
**Estado:** auditoria de órbitas adicionada ao verificador; CI pendente.

A AH.762 constrói explicitamente a ação de imagem S3 no grupo
abeliano elementar R=C0/Gamma(2) de ordem oito. A AH.764 amplia
a auditoria para calcular as órbitas dessa ação sobre os oito
elementos de R e o número de elementos fixados simultaneamente
por toda a imagem.

Essa informação é necessária para determinar a estrutura do módulo
F2[S3] subjacente a R. A cardinalidade das órbitas, por si só,
não será usada para declarar uma decomposição em submódulos:
a etapa deve também identificar os vetores e verificar a estrutura
linear das ações.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`
(com cálculo de órbitas e pontos fixos).
