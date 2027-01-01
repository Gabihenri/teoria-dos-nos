# AH.7.864 — compatibilidade tridimensional do esqueleto de cruzamentos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; resultado pendente.

A AH.863 construiu reparametrizações PL crescentes para cada arco individual. A AH.864 verifica se os dados de evento assim pareados são compatíveis quando os dois ramos de cada cruzamento são considerados conjuntamente no espaço tridimensional.

Para cada painel e cada par AB, AC e BC, a rotina avalia o ponto da forma normal correspondente ao parâmetro de cruzamento. Exige que os dois fios do par produzam exatamente a mesma coordenada projetada e mantenham alturas distintas, com ordem A>B>C. Os seis cruzamentos de painel são verificados com aritmética racional exata.

A verificação usa a forma normal (A(x)=(x,0,2)), (B(x)=(x,x,1)), (C_t(x)=(x,-x+t,0)), com (t=1/4) no painel Before e (t=-1/4) no painel After.

**Limite essencial:** a AH.864 verifica somente o esqueleto finito dos seis eventos de cruzamento e sua compatibilidade tridimensional. Não estende as correspondências a todos os pontos dos arcos, não constrói um mapa comum do disco e não prova conjugação ambiente relativa aos extremos. A diferença entre correspondência de eventos e correspondência geométrica global deve permanecer explícita.

Verificador: `verificadores/tn_v_008_coherent_lifted_event_skeleton.py`. Workflow: `.github/workflows/tn-v-008-coherent-lifted-event-skeleton.yml`.


## Resultado da CI — 01/01/2027

CI AH.864 `53198252575`: **success**. Foram conferidos os seis eventos dos dois painéis. Before: AB em ((0,0)), alturas 2/1; AC em ((1/4,0)), alturas 2/0; BC em ((1/8,1/8)), alturas 1/0. After: AB em ((0,0)), alturas 2/1; AC em ((-1/4,0)), alturas 2/0; BC em ((-1/8,-1/8)), alturas 1/0. Em cada par, os dois ramos chegam à mesma coordenada projetada, com alturas distintas e na ordem A>B>C.

O certificado confirma compatibilidade tridimensional do esqueleto dos cruzamentos. Não estende a correspondência ao interior completo dos arcos nem produz conjugação ambiente global.
