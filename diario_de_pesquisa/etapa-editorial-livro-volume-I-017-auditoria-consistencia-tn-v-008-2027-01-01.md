# Etapa editorial 017 — auditoria de consistência do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós, Livro Volume I; revisão do verificador planar e do inventário editorial.  
**Estado:** homologada por CI editorial `53182639612` (sucesso; os passos Verify editorial dossier e Audit Reidemeister crossing geometry concluíram com sucesso).

## 1. Falha de consistência identificada

A leitura integral do verificador `verificadores/reidemeister_diagram_geometry.py` revelou uma segunda seção antiga, duplicada, que ainda utilizava a coordenada anterior e incorreta para B–C no painel After:
[
(144680/127,;39355/127).
]
A coordenada calculada a partir dos segmentos publicados é
[
(76360/67,;20780/67).
]
A referência antiga foi removida de todas as ocorrências do verificador, inclusive na seção que reconstrói a poligonal a partir dos vértices.

## 2. Inventário editorial

A página do Volume I ainda declarava 33 documentos numerados, embora o Capítulo 34 já estivesse presente. O total foi corrigido para 34, abrangendo os capítulos 01–34. A asserção automatizada do dossiê editorial já havia sido atualizada para esse total.

## 3. Limite matemático

A auditoria confirma os cruzamentos e a ordem combinatória do diagrama atual. Não fornece ainda uma isotopia planar parametrizada, relativa aos extremos, entre os dois sistemas poligonais; portanto, não certifica por si só a isotopia ambiente específica do SVG. A realização normal-form compactamente suportada do Capítulo 33 permanece uma prova separada.

## 4. Arquivos tocados

- `verificadores/reidemeister_diagram_geometry.py`: remoção da coordenada antiga B–C After.
- `docs/livro-volume-I/index.md`: total de 34 documentos numerados.
- Este diário registra a auditoria e os limites.

A etapa somente será homologada depois que a CI editorial executar com sucesso o dossiê e a auditoria geométrica no mesmo commit.
