# Retificação da Etapa 292 — escopo da calibração local — 15/12/2026

A auditoria para a Etapa 293 identificou que a redação original da Etapa 292 superestimava o resultado. O cálculo com os quatro raios prova a ordem cíclica planar a partir de t_O, t_U e da orientação do plano. Entretanto, o código anterior definia o expoente de conjugação por uma fórmula candidata e verificava que a ordem cíclica coincidia com essa definição. Isso é uma verificação de consistência de uma calibração, não uma derivação independente da regra de Wirtinger.

A afirmação segura é: p det(t_O,t_U)>0 equivale à ordem (U_in,O_out,U_out,O_in), na leitura cíclica orientada iniciada em U_in; para determinante negativo, obtém-se (U_in,O_in,U_out,O_out).

Não foi demonstrado, apenas a partir dessa ordem planar, qual conjugação positiva deve ser associada a cada ordem. Para isso é necessário construir explicitamente o laço meridiano positivo em S^3\L, determinar sua orientação pela regra da mão direita e acompanhar a homotopia do ponto-base através do cruzamento, mantendo a convenção de sobreposição. A nota de rodapé de Meilhan fixa a interpretação do meridiano positivo, mas a demonstração 3-dimensional ainda não foi escrita.

O script foi corrigido para nomear o resultado como candidate_rotation_bit e declarar que a correspondência com epsilon permanece uma calibração. O certificado foi atualizado. Nenhuma conclusão sobre writhe foi feita. A seleção da máscara 7 continua condicional.
