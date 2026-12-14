# Desenvolvimento — teorema de Reidemeister, caso suave (14/12/2026)

## Objetivo da sessão

Substituir o registro apenas enunciativo do teorema de Reidemeister por uma demonstração estudada no quadro suave, deixando explícitas as dependências analíticas e topológicas.

## Fonte principal consultada

P. S. Ozsváth, A. I. Stipsicz e Z. Szabó, *Grid Homology for Knots and Links*, versão preliminar, Appendix B, §B.1, pp. 367–370. A seção apresenta uma prova via teoria de singularidades: a isotopia gera um mapa de uma superfície em uma 3-variedade; após perturbação genérica, as singularidades relevantes são singularidades de Whitney, tangências da curva de pontos duplos e pontos triplos.

A prova do repositório segue essa estratégia. A referência bibliográfica ainda precisa ser completada com os dados da edição publicada e conferida antes de uso formal.

## Conteúdo produzido

Foi criado `fundamentos/02-teorema-reidemeister-prova-suave.md`, com:
- enunciado restrito a enlaces suaves e isotopia suave;
- argumento local de que os movimentos I, II e III preservam o tipo de enlace;
- construção da aplicação φ a partir da isotopia e da projeção;
- uso da forma local de Whitney ((x,y)↦(x^2,xy,y));
- classificação dos eventos genéricos em I, II e III;
- conclusão por finitude dos parâmetros excepcionais;
- quadro de dependências e limites.

## Auditoria e ressalvas

1. A prova usa teoremas de genericidade/transversalidade e a forma normal de Whitney. Portanto, não é uma demonstração elementar independente desses resultados.
2. A versão apresentada é suave. A versão PL deve ser estudada por argumento próprio, por exemplo via triangulação e movimentos elementares.
3. Não se estende a embeddings selvagens.
4. A direção “movimentos implicam isotopia” foi explicada geometricamente por isotopias locais apoiadas em bolas; uma formalização coordenada de cada família local pode ser desenvolvida em etapa posterior.
5. Não foi feita alegação de originalidade: trata-se de exposição de um teorema clássico.

## Próximas tarefas

- Conferir a referência editorial completa de Ozsváth–Stipsicz–Szabó e identificar precisamente as referências [199] e [228] usadas por eles.
- Desenvolver diagramas locais dos três eventos e das formas normais.
- Estudar uma prova PL independente.
- Só depois avançar para invariantes clássicos, começando pelo número mínimo de cruzamentos e suas limitações.

## Classificação

**Resultado estudado:** demonstração do teorema de Reidemeister no caso suave, dependente de resultados clássicos de singularidades e posição geral.  
**Pendente:** formalização detalhada das perturbações relativas aos extremos e prova PL independente.
