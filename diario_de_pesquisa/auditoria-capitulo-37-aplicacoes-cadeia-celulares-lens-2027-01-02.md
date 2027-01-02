# Auditoria editorial preliminar — Capítulo 37

Data: 02/01/2027.

## Plano e fontes existentes

A matriz editorial reserva o Capítulo 37 para “Aplicações de cadeia celulares para espaços lens”. Não havia documento numerado 37 em `docs/pesquisa/`. A síntese foi construída a partir de:
- Capítulo 19: classificação e convenções dos espaços lens;
- Capítulo 20: complexos celulares e torção de Reidemeister;
- diário AH.7.401: mapa celular explícito (L(7,1)	o L(7,2));
- diário AH.7.403: cálculo separado do cone e da torção.

## Auditoria matemática

Foram transcritas as identificações de anéis do registro AH.7.401 sem misturar os geradores:
- domínio: (gmapsto t^2);
- contradomínio: (g'mapsto t);
- (Lambda=mathbb Z[t]/(t^7-1)).

Os diferenciais usados são (t^2-1,N,t^2-1) no domínio e (t-1,N,t^4-1) no contradomínio. As componentes do mapa são (F_0=1), (F_1=F_2=1+t+t^4+t^5), (F_3=t-t^3+t^5).

As identidades de cadeia foram preservadas:
[
(t^4-1)F_1=t^2-1,quad NF_2=F_1N=4N,quad
(t-1)F_3=(t^2-1)F_2.
]
A última segue de (F_3=(1+t)F_2-N). O texto distingue o mapa de cadeias, a realização topológica pela referência Davis–Kirk e o cálculo de torção do cone, que fica referenciado ao registro AH.7.403. Não se atribui ao mapa de cadeias, isoladamente, a conclusão sobre torção.

## Referência

Foi adicionada a entrada bibliográfica Davis–Kirk, *Lecture Notes in Algebraic Topology*, Graduate Studies in Mathematics 35, American Mathematical Society, 2001. O capítulo remete à seção 11.6, Teorema 11.35 e equações (11.8)–(11.10), conforme o registro técnico AH.7.401. A conferência de paginação/edição integral permanece recomendada na revisão bibliográfica final.

## Classificação

- **Demonstrado no capítulo:** as identidades de cadeia e a propriedade de mapa de complexos para as componentes declaradas.
- **Teorema externo:** existência da equivalência homotópica no caso específico, segundo Davis–Kirk.
- **Verificado computacionalmente:** o registro AH.7.401 relata verificação algébrica exata; não se reivindica nova CI neste capítulo.
- **Condicional:** interpretação topológica depende das convenções de identificação dos anéis e da realização citada.
- **Em aberto:** extensão a famílias gerais e cálculo de torções de outras equivalências.

## Estado

Criados fonte Markdown e LaTeX, integração no mestre e atualização dos índices/navegação. O capítulo é **TRABALHO EDITORIAL**. Build, verificador editorial, Pages e inspeção visual da nova versão ainda precisam concluir. Nenhuma submissão é alegada.
