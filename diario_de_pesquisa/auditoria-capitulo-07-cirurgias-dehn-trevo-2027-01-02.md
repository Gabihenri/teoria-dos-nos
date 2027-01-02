# Auditoria de continuidade — Capítulo 7: cirurgias de Dehn no trevo

Data: 2027-01-02  
Fonte primária auditada: `docs/pesquisa/07-cirurgias-dehn-trevo-geometria-seifert.md`  
Blob SHA da fonte: `2a3e9043d7ef0bc1f502948a767b92273cd11b23`

## 1. Escopo e método

A auditoria partiu do documento-fonte real, não de uma reconstrução inferida. Foram cotejadas as afirmações com os registros internos das Etapas 557 e 558 e com os verificadores `scripts/trefoil_seifert_dehn_audit_stage557.py` e `scripts/trefoil_seifert_central_cross_audit_stage558.py`. O objetivo é determinar se o texto está apto à conversão editorial para o Volume I, não homologar novos teoremas.

## 2. Resultado matemático por afirmação

### 2.1 Convenção periférica e distância à fibra — CONFIRMADO

O texto fixa o trevo destro (T(2,3)), base meridiano–longitude preferida ((\mu,\lambda)), e fibra (f=6\mu+\lambda). A interseção mínima entre inclinações primitivas é o determinante absoluto, logo
[
\Delta_T(P\mu+Q\lambda,6\mu+\lambda)=|P-6Q|.
]
A Etapa 557 coteja explicitamente a conversão de Moser (p_M=Q, q_M=-P), obtendo a mesma multiplicidade (|6Q-P|). O script Stage 557 testa a conversão e os casos meridional, longitudinal e paralelo à fibra. Ressalva preservada: a inclinação deve ser primitiva, (gcd(P,Q)=1).

### 2.2 Base orbifold e característica de Euler — CONFIRMADO COM DOMÍNIO EXPLÍCITO

Para (\Delta\geq1), a base é (S^2(2,3,\Delta)), omitindo o cone de ordem 1 quando (\Delta=1). O cálculo
[
\chi_{\rm orb}=\frac12+\frac13+\frac1\Delta-1=\frac1\Delta-\frac16
]
está correto. Os regimes da tabela — esférico para (1\leq\Delta\leq5), euclidiano para (\Delta=6), hiperbólico para (\Delta\geq7) — classificam a **base orbifold**.

A ressalva do texto de que isso não classifica, isoladamente, a geometria total é necessária e correta.

### 2.3 Número racional de Euler — CONFIRMADO COM CONVENÇÃO E EXCEÇÕES

Na convenção (e=b-\sum_i\beta_i/\alpha_i), as Etapas 557–558 sustentam
[
|e|=\frac{|P|}{6\Delta},\quad \Delta>0.
]
A Etapa 558 também registra a forma com sinal (e=sP/(6\Delta)), (P-6Q=s\Delta), sob as convenções fixadas. A normalização explícita dos invariantes preserva (e).

Duas exceções estão corretamente separadas:
- (P=0,Q=1): (e=0), homologia infinita; não aplicar a fórmula de ordem finita de (H_1).
- (\Delta=0): inclinação paralela à fibra; não existe cone de ordem zero e a descrição por (S^2(2,3,\Delta)) não se aplica.

### 2.4 Caso paralelo à fibra — CONFIRMADO, MAS EXIGE CITAÇÃO DIRETA

A Etapa 557 atribui a Moser, Proposição 4, o preenchimento redutível (L(3,2)\#L(2,3)). O texto atual diz “redutível” e remete à Etapa 557, mas não inclui a decomposição nem uma citação bibliográfica junto à frase. Para o capítulo do livro, incluir a citação primária a Moser e explicitar a soma conexa, após confirmar a normalização dos espaços lenticulares adotada no capítulo.

### 2.5 Exemplos aritméticos — CONFIRMADOS

Os cinco exemplos foram recalculados diretamente:
- ((1,0)): (\Delta=1), (\chi_{orb}=5/6), (|e|=1/6).
- ((5,1)): (\Delta=1), (\chi_{orb}=5/6), (|e|=5/6).
- ((5,2)): (\Delta=7), (\chi_{orb}=-1/42), (|e|=5/42).
- ((0,1)): (\Delta=6), (\chi_{orb}=0), (e=0).
- ((6,1)): (\Delta=0), caso separado.

Todos os pares são primitivos. Os exemplos não constituem enumeração exaustiva.

### 2.6 Parametrização do trevo — CORRETA COMO MODELO ILUSTRATIVO

A parametrização
[
((R+r\cos 3t)\cos 2t,\ (R+r\cos 3t)\sin 2t,\ r\sin 3t)
]
com (R=2,r=1) descreve uma curva fechada sobre o toro de revolução e representa o padrão toroidal (T(2,3)). O script correspondente desenha toro, curva e projeção, mas não modela o preenchimento de Dehn nem certifica isotopia. A ressalva já presente no texto deve ser mantida.

## 3. Pontos editoriais e bibliográficos

1. Inserir a citação de Moser diretamente nas afirmações sobre (S^2(2,3,\Delta)), multiplicidade e cirurgia paralela à fibra. A bibliografia atual lista Moser, mas não há citação no corpo do documento.
2. Citar Hanselman–Rasmussen–Watson junto à fibra (6\mu+\lambda), pois é a fonte moderna identificada na Etapa 557 para essa inclinação periférica do trevo destro.
3. A referência Nicolaescu está listada, mas o texto não precisa invocá-la para uma classificação completa de geometrias; a Etapa 557 também cita Ni–Zhang como suporte à distinção entre geometria da base e geometria total. Se a seção continuar apenas com regimes da base, deixar explícito que não fornece a classificação geométrica total.
4. Corrigir a frase “a auditoria das Etapas 557–558 fornece” para “a Etapa 558 normaliza os invariantes e a Etapa 557 coteja a conversão e as exceções”, evitando atribuir à etapa errada o desenvolvimento algébrico.
5. Na tabela, trocar “esférica, sem cone efetivo de ordem 1” por “esférica; o cone de ordem 1 é omitido”, formulação mais precisa.
6. O diagrama Mermaid é legível como fluxo lógico, mas a saída (\Delta=0) deve ser anotada como o caso redutível separado e a seta para “combinar (\chi_{orb}) e (e)” não deve sugerir que essa combinação classifica automaticamente a geometria sem citar o teorema de classificação aplicável.

## 4. Estado de verificação

- Etapa 557: CI interna registrada como aprovada, execução `49624371308`; script testa conversão de Moser, distância à fibra, primitividade, caso longitudinal e inclinação paralela à fibra.
- Etapa 558: CI interna registrada como aprovada, execução `49625062786`; script testa normalização, Euler racional, SNF, ordem da fibra, aritmética da cohomologia de extensões e sobrejetividade de coordenadas.
- As verificações computacionais dão suporte às identidades e aos exemplos finitos codificados; não substituem os teoremas de Moser, as classificações de grupos binários ou a prova topológica geral.

## 5. Decisão editorial

**CORRIGIR ANTES DA CONVERSÃO FINAL PARA LaTeX.**

O núcleo matemático e as contas apresentadas são consistentes com as auditorias internas citadas. A principal pendência é editorial/bibliográfica: inserir citações no corpo, tornar explícita a soma conexa do caso (\Delta=0) com convenção de espaços lenticulares confirmada, e manter separadas geometria da base e geometria total. Não há motivo nesta auditoria para descartar o capítulo, mas também não há base para declará-lo integralmente aprovado ou pronto para submissão.

## 6. Próxima ação

Aplicar as correções bibliográficas e de escopo no documento-fonte; depois converter para `latex/volume-I/chapters/ch07-dehn-surgery-trefoil.tex`, incluir no `main.tex`, compilar e realizar auditoria visual própria. A conversão não deve preceder a resolução da notação da soma conexa de lentes.
