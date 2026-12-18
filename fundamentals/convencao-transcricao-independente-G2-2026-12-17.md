# Convenção de transcrição independente de G2 — protocolo parametrizado (17/12/2026)

## Objetivo e limite

Este documento fixa um formato inequívoco para uma futura transcrição dos painéis de G2. Ele não contém uma transcrição dos desenhos de Carmi–Cohen e não atribui a eles dados que não tenham sido lidos diretamente. Em particular, os códigos PD apresentados pela auditoria externa permanecem ocultos durante a primeira transcrição independente.

A meta é separar quatro tarefas que não podem ser confundidas:

1. leitura visual do painel;
2. codificação combinatória do tangle;
3. verificação de que a codificação descreve um embedding planar com os dados declarados;
4. comparação de invariantes entre fechamentos, seguida da inferência topológica permitida.

## 1. Convenção geométrica de referência

Fixamos o disco de plantio como um disco orientado positivamente no plano. A orientação positiva do plano é anti-horária.

Os quatro portos da fronteira recebem rótulos persistentes (p_0,p_1,p_2,p_3), em ordem anti-horária, começando por um porto de referência escolhido e marcado no próprio painel. O rótulo não pode ser redefinido entre painéis para melhorar uma correspondência. Se a figura não permitir identificar o mesmo porto entre dois estágios, a correspondência fica marcada como indeterminada.

Cada strand é orientado. Em cada porto, registramos se a strand entra no disco ou sai dele. A assinatura orientada da fronteira é, portanto, uma palavra ordenada de quatro símbolos (IN/OUT), junto com a identificação do strand incidente em cada porto.

## 2. Dados locais de um crossing

Para cada crossing (c), registramos quatro semiarcos distintos (h_0,h_1,h_2,h_3), na ordem cíclica anti-horária vista no plano. A ordem cíclica é parte dos dados, não apenas o conjunto dos quatro semiarcos.

Os dois ramos locais são os pares opostos:
- ramo (A_c={h_0,h_2});
- ramo (B_c={h_1,h_3}).

O campo `over_strand` identifica qual desses dois ramos passa por cima. O outro é o ramo inferior. O identificador da strand global deve concordar com os dois semiarcos do ramo.

A orientação de cada semiarco é registrada relativamente ao crossing: `toward_crossing` ou `away_from_crossing`. Isso permite reconstruir a orientação de cada strand sem inferi-la apenas pelo desenho.

## 3. Convenção de sinal — definição operacional

Para impedir ambiguidades de convenção, o sinal será calculado a partir dos vetores tangentes orientados no crossing, e não copiado visualmente.

Se (u_o) é o vetor tangente orientado do ramo superior e (u_u) o vetor tangente orientado do ramo inferior, definimos neste projeto:

[
operatorname{sgn}_{proj}(c)=operatorname{sign}(det(u_o,u_u)).
]

Essa é uma convenção interna explícita. Antes de compará-la com a convenção de sinais do artigo, será necessário calibrá-la em um crossing cujo sinal esteja declarado inequivocamente na fonte. Se a calibração indicar a convenção oposta, a conversão será global e documentada; não se alterarão sinais individualmente.

Quando o desenho não determina com segurança os vetores orientados ou o ramo superior, o sinal deve ser `unknown`, nunca estimado.

## 4. Continuidade dos arcos e identidade dos portos

Cada semiarco de crossing pertence a exatamente um arco global. Um arco global:
- conecta um porto a um semiarco;
- conecta dois semiarcos;
- ou, se permitido pela classe de objeto estudada, é uma componente fechada sem portos.

A lista de arcos deve formar uma partição dos semiarcos e dos portos incidentes. Não se permite que um semiarco seja usado por dois arcos globais, nem que um porto tenha duas incidências.

IDs podem persistir entre painéis somente quando a continuidade visual estiver estabelecida. Quando a identidade não puder ser acompanhada, cria-se um ID novo e registra-se a relação como incerta; não se presume persistência.

## 5. Registro independente dos painéis

Cada painel (omega_i) será transcrito em uma ficha separada, contendo:

| Campo | Conteúdo obrigatório |
|---|---|
| painel | (omega_i) e página/figura |
| orientação do plano | referência visual usada para fixar anti-horário |
| portos | ordem cíclica e identificadores |
| assinatura de fronteira | strand e IN/OUT em cada porto |
| crossings | IDs, ordem cíclica dos quatro semiarcos |
| ramos | pares opostos e identificação das strands |
| sobrecruzamento | ramo superior e evidência visual |
| orientação | sentido de cada semiarco |
| sinal | determinante calculado ou `unknown` |
| arcos globais | partição dos semiarcos/portos |
| incertezas | ambiguidades visuais explicitadas |

A primeira passagem deve ser preenchida sem consultar os códigos PD da auditoria de Barnett. A segunda passagem será feita por outro leitor, também sem acesso à primeira transcrição. Só depois as duas versões serão comparadas.

## 6. Verificações combinatórias e topológicas

Uma transcrição candidata só passa à etapa de cálculo de invariantes se satisfizer:

1. cada crossing tem exatamente quatro semiarcos distintos;
2. a ordem cíclica é uma rotação válida e não uma permutação arbitrária;
3. os pares opostos definem exatamente dois ramos por crossing;
4. cada ramo tem uma única classificação over/under;
5. cada semiarco pertence a exatamente um arco global;
6. cada porto tem exatamente uma incidência;
7. as orientações são consistentes ao longo de cada strand;
8. a rotação do grafo admite uma realização planar compatível com a fronteira;
9. a assinatura orientada da fronteira coincide com a que foi efetivamente lida no painel;
10. a correspondência entre painéis preserva os portos, salvo movimento explicitamente autorizado.

A verificação algorítmica desses itens certifica apenas a consistência da transcrição fornecida. A correspondência entre os dados e a figura continua sendo uma obrigação de auditoria visual independente.

## 7. Comparação com a auditoria externa

Somente após congelar as duas transcrições independentes serão abertos os três códigos PD externos. A comparação será feita em camadas:

- igualdade de número de crossings e de componentes;
- igualdade de incidências e ordem cíclica, módulo apenas as equivalências declaradas;
- igualdade de informação over/under;
- compatibilidade da orientação e da assinatura dos portos;
- equivalência combinatória dos diagramas;
- cálculo independente do bracket de Kauffman e do span.

Uma divergência não será resolvida por ajuste manual para coincidir com a auditoria externa. Ela será registrada no primeiro dado local em que as leituras discordarem.

## 8. Consequências lógicas permitidas

Se a transcrição própria e a correspondência figura→PD forem verificadas, e se os brackets dos fechamentos relevantes tiverem spans diferentes, segue que esses fechamentos não representam links isotópicos.

Para concluir que os tangles originais não são isotópicos relativamente à fronteira, ainda será necessário justificar que a isotopia relativa à fronteira induziria a isotopia dos fechamentos usados. A escolha do fechamento e a preservação dos portos devem ser explicitadas.

Não se deve saltar diretamente de uma discrepância algébrica entre códigos PD externos para uma refutação geométrica independente de G2 antes de validar a correspondência figura→PD.

## 9. Estado e próxima ação

**Estado:** protocolo de leitura e validação definido; nenhuma nova transcrição geométrica foi produzida neste documento. G2 continua sob objeção séria e sem homologação geométrica independente.

**Próxima ação:** executar a primeira leitura independente dos painéis (omega_1,ldots,omega_5), preenchendo as fichas sem consultar os códigos PD externos. Se um dado não estiver legível, registrar `unknown` e preservar a lacuna.

## Referências de trabalho

- Carmi, Avishy; Cohen, Eliahu. *On trivial Jones–Vassiliev polynomials*. arXiv:2606.22410v1, especialmente pp. 45–46.
- Barnett, Caleb. *Jones unknot detection: a concrete failure in the claimed proof*. Auditoria de Carmi–Cohen v1, 31 out. 2026. Usar apenas na fase comparativa, após congelar as transcrições independentes.
