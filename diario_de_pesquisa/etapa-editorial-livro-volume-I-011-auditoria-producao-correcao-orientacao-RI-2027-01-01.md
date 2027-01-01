# Etapa editorial Livro Volume I — 011: auditoria visual das exportações e correção da orientação em RI

**Data:** 2027-01-01  
**Escopo:** inspeção dos PDFs/EPS de produção dos movimentos I–III.  
**Estado:** RI corrigido; exportações regeneradas; CI e Pages aprovados; inspeção visual dos PDFs realizada.

## 1. Inspeção dos arquivos de produção

O artefato de produção anterior foi baixado e os três PDFs foram renderizados para inspeção visual. Essa revisão encontrou um defeito não coberto pelos testes de assinatura dos arquivos: em TN-V-006, a seta de orientação estava no fim do redesenho parcial do sobrepassante, em um ponto interno do arco, e não no extremo verdadeiro da curva.

A fonte SVG foi corrigida:
- a seta de orientação foi retirada do caminho duplicado usado apenas para redesenhar o sobrepassante;
- a seta foi colocada no caminho imerso completo, na extremidade real (1095,330);
- o cruzamento duplo e a lacuna do subpassante foram preservados;
- foi adicionada uma asserção de CI para impedir que a seta volte a ser posicionada no fim do trecho duplicado.

A nova renderização do PDF de RI foi aberta e inspecionada: a seta agora aparece na extremidade direita real do arco. O desenho continua marcado como rascunho, pois a revisão topológica independente ainda não foi concluída.

## 2. Exportações regeneradas

- Workflow de exportação: **53172942217**.
- Job: **164658998707** — sucesso.
- Instalação do Inkscape, exportação vetorial, validação de PDF/EPS e upload do artefato: todos concluídos com sucesso.
- Artefato: **18415062483**, nome volume-i-reidemeister-production-pdf-eps.
- Inclui os seis arquivos PDF/EPS de RI, RII e RIII.

A inspeção visual foi feita a partir do PDF atualizado de RI. Os PDFs de RII e RIII também foram renderizados e inspecionados; não foram encontradas sobreposições de setas que comprometam a leitura dos três extremos no RIII. A inspeção dos artefatos não equivale à revisão topológica independente.

## 3. CI editorial e publicação

- CI editorial **53173060321** — sucesso; inclui verificador de geometria e asserção da posição da seta de RI.
- Pages **53173059976** — sucesso; publicação da documentação e do SVG atualizado.
- CI editorial adicional **53172942190** — sucesso.

## 4. Limites e próximos passos

1. Confirmar no navegador a versão pública atualizada do TN-V-006; a ferramenta de navegação desta sessão não conseguiu abrir os SVGs públicos.
2. Revisar matematicamente a realização espacial e a isotopia local dos três diagramas, não apenas suas projeções.
3. Conferir as especificações de produção da editora antes da submissão.
4. Avaliar se o RI deve mostrar também a variante espelhada do curl.

A identificação da colagem C15 e Wh(C15) permanece em aberto.
