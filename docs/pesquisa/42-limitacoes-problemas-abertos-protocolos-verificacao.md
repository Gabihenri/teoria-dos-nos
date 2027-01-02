# 42. Limitações, problemas abertos e protocolos de verificação

**Estado editorial:** síntese de trabalho. Este capítulo organiza o que ainda não está demonstrado, os tipos de evidência admissíveis e os procedimentos mínimos para que resultados algébricos, computacionais e topológicos não sejam confundidos.

## 42.1. Por que um livro precisa registrar limites

Uma cadeia de cálculos pode ser internamente correta e ainda não responder à pergunta topológica que a motivou. Uma identidade em um anel ciclotômico não identifica, sem um mapa de comparação, a classe de torção de uma colagem geométrica. Uma execução computacional bem-sucedida verifica apenas as propriedades codificadas no verificador, sob suas hipóteses e entradas.

Por isso, cada afirmação deve indicar seu objeto, hipóteses, método de prova, escopo e dependências.

## 42.2. Escala de evidência

Adotamos cinco categorias, que não são intercambiáveis:

1. **Demonstrado:** segue de uma prova matemática explicitada ou de um teorema citado com hipóteses conferidas.
2. **Verificado computacionalmente:** uma implementação finita verificou identidades, casos ou certificados especificados; a conclusão não excede o domínio coberto.
3. **Condicional:** depende de uma hipótese, identificação, lema ou cálculo ainda não estabelecido.
4. **Conjectural:** há evidência ou motivação, mas falta prova.
5. **Em aberto:** a questão está formulada e não foi resolvida no acervo.

Uma CI verde confirma a execução de um workflow; não converte automaticamente uma afirmação computacional em teorema nem uma auditoria restrita em homologação global.

## 42.3. Problemas abertos centrais do Volume I

### 42.3.1. Colagem geométrica C15

A torção da colagem geométrica original C15 permanece em aberto. Os cálculos de unidades residuais, modelos algébricos auxiliares, grafos e árvores geradoras não identificam, por si, o mapa celular da colagem original. É necessário construir e documentar essa identificação, definir as convenções de bases e graus, obter o complexo de cadeias relevante e calcular a classe resultante em \(\operatorname{Wh}(C_{15})\).

### 42.3.2. AH.854 e a reconciliação de eventos

AH.854 não está homologada como auditoria completa. Os registros AH.856, AH.847 e AH.889–890 contêm discrepâncias diagnósticas preservadas. A existência de verificadores parciais homologados não elimina a divergência entre os livros de eventos nem autoriza uma classificação topológica dos instantes algébricos. A reconciliação exige predicados equivalentes, enumeração completa e prova de que os casos de fronteira foram tratados.

### 42.3.3. Escopo de AH.886

AH.886 está homologada apenas no escopo algébrico restrito descrito no índice mestre: censo de cruzamentos únicos em representantes racionais de células abertas. Não classifica, isoladamente, todos os eventos nos instantes algébricos, não certifica a ordem over/under nesses instantes e não substitui a extensão ambiente nem AH.854.

### 42.3.4. Grupos de Whitehead e torção específica

Para C7, a identificação de unidades com todo o grupo de Whitehead requer controle de \(SK_1\), da sequência de Mayer–Vietoris e dos índices integrais relevantes. Para C11, um sub-reticulado explícito de unidades ciclotômicas não deve ser chamado de base integral sem prova de índice um. Para uma equivalência particular entre espaços lens, as coordenadas de \(\tau(f)\) exigem o mapa celular, suas bases e uma identificação integral válida do alvo.

## 42.4. Protocolo mínimo para resultados algébricos

Para cada identidade ou classe:
- declarar o anel, o módulo e a convenção de sinais;
- explicitar a base e provar que é integral quando essa propriedade for usada;
- registrar redução, pivôs, inversos e mudanças de base;
- distinguir igualdade em \(K_1(R)\), imagem em \(\operatorname{Wh}(\pi)\) e coordenadas em uma base integral;
- conservar certificados e scripts reproduzíveis;
- informar exatamente quais hipóteses o verificador testa.

Uma igualdade simbólica ou numérica não demonstra, sem argumento adicional, que os elementos escolhidos geram todo o grupo.

## 42.5. Protocolo mínimo para resultados topológicos e geométricos

Para cada mapa:
- definir domínio, contradomínio, orientação e convenções celulares;
- especificar a aplicação em células e demonstrar compatibilidade com as diferenciais;
- verificar as identidades de cadeia e as condições de equivalência alegadas;
- construir o cone ou complexo auxiliar quando necessário;
- documentar bases, ordenações e convenções usadas no cálculo da torção;
- provar que o modelo algébrico corresponde ao objeto geométrico original;
- separar isotopia, equivalência homotópica, equivalência simples e homeomorfismo.

Uma sequência de verificações locais não implica automaticamente uma isotopia ambiente global; a extensão e a compatibilidade devem ser demonstradas.

## 42.6. Protocolo computacional e de CI

Cada execução deve registrar:
- commit exato, versão do código e dependências;
- entradas, parâmetros, precisão e tolerâncias;
- propriedades verificadas e invariantes preservados;
- número e natureza dos casos examinados;
- artefatos produzidos, logs e hashes;
- limitações conhecidas e testes negativos relevantes.

A homologação deve corresponder ao escopo explícito do verificador. Builds cancelados, artefatos de commits anteriores e páginas publicadas de versões diferentes não podem ser usados como evidência da revisão atual.

## 42.7. Auditoria editorial e visual

Antes de considerar um capítulo pronto:
- conferir proveniência e referências primárias;
- verificar rótulos, citações e referências cruzadas;
- compilar o mestre completo e registrar o commit do PDF;
- inspecionar as páginas renderizadas, inclusive tabelas, diagramas, fórmulas e margens;
- registrar separadamente aprovação visual e aprovação matemática;
- verificar acessibilidade estrutural do PDF, sem inferi-la da mera incorporação de fontes.

## 42.8. Quadro de estado epistemológico

| Questão | Estado registrado | Próxima obrigação |
|---|---|---|
| Torção da colagem original C15 | Em aberto | Identificar mapa celular original e calcular sua classe |
| AH.854 | Não homologada | Reconciliar os livros de eventos e auditar os casos de fronteira |
| AH.886 | Homologada em escopo restrito | Não extrapolar além do censo em células abertas |
| Base integral de \(\operatorname{Wh}(C_7)\) | Não estabelecida por unidades Bass apenas | Provar identificação e índice integral |
| Base integral de \(\operatorname{Wh}(C_{11})\) | Não estabelecida | Controlar índice do sub-reticulado |
| Torção de equivalência lens específica | Depende do mapa e das bases | Construir mapa celular e calcular coordenadas |
| PDF/UA do Volume I | Não certificado | Auditoria estrutural de acessibilidade |

## 42.9. Conclusão

A contribuição metodológica deste capítulo é uma disciplina de escopo: cada resultado deve ser apresentado com a força lógica que efetivamente possui. O acervo reúne provas, cálculos exatos, verificações computacionais e investigações em andamento; a síntese não os uniformiza nem apaga divergências.

**Ressalva central:** a torção da colagem geométrica original C15 continua em aberto. AH.854 continua não homologada como auditoria completa; AH.886 permanece homologada somente em seu escopo restrito.

**Estado:** capítulo de trabalho, sujeito à revisão bibliográfica, compilação e inspeção visual.
