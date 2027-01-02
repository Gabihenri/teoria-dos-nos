# Etapa editorial 026 — MathJax, reversão AH e gate visual

**Data:** 02/01/2027  
**Escopo:** retomada editorial do Volume I e registro fiel do estado AH após o commit `577c14d`.

## 1. Verificação do commit

No commit `577c14d01f743164c8064c1b208476f0b6965298`, passaram AH.856 (run 53232525514), AH.889 (53232525806), AH.890 (53232525525), AH.857 (53232525569), AH.886 (53232525414), AH.885 (53232525630), AH.860 (53232525618), AH.861 (53232525488), AH.859 (53232525494) e publicação Pages (53232525417). A tentativa anterior `d2766bf` foi revertida porque alterou incorretamente a ordem de argumentos de `sign_at_root` e falhou. A reversão preserva a chamada original correta.

## 2. Divergência científica

AH.856 e AH.841 continuam sem reconciliação registro a registro. As CIs aprovadas verificam os respectivos programas, não provam que a enumeração de raízes e os predicados sejam equivalentes. A próxima auditoria deve compartilhar os mesmos objetos algébricos, raízes isoladas, segmentos e quatro orientações, produzindo um ledger comum com chaves estáveis e certificados exatos. AH.854 não homologada. AH.876 refuta o leque como ponte. AH.879 não obstrui a isotopia ambiente tridimensional. A identificação da colagem original C15 e a classe em `Wh(C15)` permanecem abertas.

## 3. Resíduo matemático de renderização

A configuração MkDocs usava arithmatex genérico e carregava MathJax, mas não tinha configuração explícita de delimitadores/processamento. Foi adicionado `docs/javascripts/mathjax-config.js` antes do script MathJax, com delimitadores inline/display e suporte AMS, e a referência foi incluída em `mkdocs.yml`. O objetivo é evitar que comandos como `\\cdot` e `\\leq` apareçam como texto literal em vez de símbolos.

**Limite de verificação:** a inspeção HTTP direta de `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` falhou nesta sessão por erro de resolução DNS, e a tentativa pelo navegador também retornou URL inacessível. Portanto, a correção da configuração está implementada na fonte, mas o resultado efetivo no site não está visualmente confirmado. Após a publicação, é necessário abrir a URL diretamente, localizar os exemplos com `\\cdot` e `\\leq`, conferir renderização e console, e registrar captura/inspeção. Não declarar correção confirmada apenas por CI ou Pages.

## 4. Gate visual

A política do inventário foi reforçada: todo diagrama, tabela, caixa, esquema, imagem ou gráfico deve ter ID, critérios, inspeção visual no PDF e site, classificação APROVADO/CORRIGIR/SUBSTITUIR e reconferência pós-correção. O resultado composicional de 8/8 do Capítulo 4 não se estende aos demais capítulos. Recursos não auditados ficam bloqueados para inclusão.

## 5. Próximos passos

1. Confirmar CI editorial e Pages para esta atualização.
2. Baixar o artefato Pages e inspecionar HTML/CSS/JS para garantir que a configuração está presente e que os delimitadores estão encapsulados corretamente.
3. Repetir acesso direto à URL pública; se DNS/rede continuar indisponível, registrar impedimento e não alegar inspeção ao vivo.
4. Retomar LaTeX capítulo por capítulo, com gate visual antes de cada inclusão; começar pelo capítulo 5 somente após auditar inventário e fonte.
5. Alternar com a auditoria AH.856/AH.841 quando a publicação e a revisão visual estiverem fechadas.

**Estado editorial:** fonte LaTeX existente, mas apenas capítulo 4 convertido; PDF/UA pendente; nenhuma submissão editorial realizada.
