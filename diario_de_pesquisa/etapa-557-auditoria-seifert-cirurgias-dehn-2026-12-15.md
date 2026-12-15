# Etapa 557 — auditoria da fibragem de Seifert e das cirurgias de Dehn no trevo — 15/12/2026

## Objetivo e escopo

Auditar as convenções periféricas, a identificação da fibra regular, a extensão da fibragem a preenchimentos, o número racional de Euler e a classificação geométrica registrada nas Etapas 518–524 e 553. A análise confronta as afirmações com o artigo original de Moser e com referências modernas que explicitam a base orbifold, a inclinação periférica e a geometria total.

## 1. Conversão explícita das convenções

O projeto usa a base meridiano-longitude preferida \((\mu,\lambda)\) e escreve uma inclinação como
\[
\alpha=P\mu+Q\lambda,\qquad \gcd(P,Q)=1.
\]
A fibra regular do exterior do trevo destro tem inclinação
\[
f=6\mu+\lambda.
\]
Hanselman–Rasmussen–Watson confirmam explicitamente que o exterior do trevo destro fibra sobre \(D^2(2,3)\), que \(\chi_{orb}=-1/6\), e que a inclinação da fibra é \(\lambda+6\mu\) na base meridiano-longitude preferida (PLMS 125 (2022), seção de exemplos do trevo, p. 951; DOI 10.1112/plms.12473).

Moser usa meridiano \(M\), longitude \(L\) e parametriza o disco meridional do toro anexado pelo vetor
\[
p_M L-q_M M.
\]
Logo a conversão para a convenção do projeto é
\[
p_M=Q,\qquad q_M=-P.
\]
Para o trevo, Moser usa \(K(r,s)\) com \(r>s>0\), portanto \(K(3,2)\), enquanto o projeto escreve \(T(2,3)\). O produto \(rs=6\) é o mesmo. O parâmetro de Moser é
\[
|rsp_M+q_M|=|6Q-P|=|P-6Q|.
\]
Assim, a fórmula do projeto
\[
\boxed{\Delta=|P-6Q|}
\]
está corretamente convertida, sem troca silenciosa de coordenadas.

## 2. Auditoria das afirmações

| Afirmação do projeto | Fonte e evidência | Estado e ressalva |
|---|---|---|
| O exterior do trevo é Seifert sobre \(D^2(2,3)\) | Moser, Teorema 2; Hanselman–Rasmussen–Watson, exemplo do trevo | Confirmada. A ação ponderada em \(S^3\) dá estabilizadores 2 e 3; a escolha de orientação distingue trevo destro e espelhado. |
| A fibra regular tem inclinação \(6\mu+\lambda\) | Hanselman–Rasmussen–Watson, p. 951 | Confirmada para o trevo destro e a base periférica preferida. Para o espelho, os sinais dependem da orientação escolhida. |
| A multiplicidade adicionada é \(\Delta=|P-6Q|\) | Moser, Proposição 3.1, após conversão \(p_M=Q, q_M=-P\) | Confirmada para preenchimento transversal à fibra. Se \(\Delta=1\), o núcleo anexado é fibra regular; se \(\Delta>1\), é excepcional. |
| A base preenchida é \(S^2(2,3,\Delta)\) para \(\Delta>0\) | Moser, Proposição 3.1 | Confirmada, omitindo a ordem 1 como ponto cônico. O caso \(\Delta=0\) não é uma base com cone de ordem zero. |
| \(\chi_{orb}=1/\Delta-1/6\) | Cálculo de Euler orbifold e base de Moser/Hanselman–Rasmussen–Watson | Confirmada para \(\Delta\geq1\). Classifica a base, não sozinha a geometria total. |
| \(|H_1|=6\Delta|e|\) | Moser, p. 741, fórmula da ordem de homologia em termos dos invariantes de Seifert | Confirmada quando \(H_1\) é finito e \(\Delta>0\), com \(e\) na convenção de número racional de Euler; o sinal depende da orientação/normalização. |
| Preenchimento longitudinal \((P,Q)=(0,1)\) tem \(H_1\cong\mathbb Z\) e \(e=0\) | Relação de homologia do preenchimento e apresentação de Seifert de Moser; Ni–Zhang | Confirmada. A fórmula de ordem finita não se aplica literalmente quando \(e=0\); nesse caso o determinante se anula e a homologia tem posto 1. |
| Geometria total depende de \(\chi_{orb}\) e \(e\) | Ni–Zhang, introdução e Tabela 1 | Confirmada: \(S^3\), Nil, \(E^3\), \(\widetilde{SL_2\mathbb R}\), \(S^2\times\mathbb R\) e \(H^2\times\mathbb R\) dependem conjuntamente dos sinais/anulamentos. |
| Preenchimento paralelo à fibra é redutível | Moser, Proposição 4 | Confirmada: \(L(3,2)\#L(2,3)\), equivalentemente a ordem de fatores escrita na Etapa 553. Não é uma fibragem Seifert fechada com multiplicidade zero. |

## 3. Pontos que exigiam ressalva

### 3.1 O preenchimento meridional não é um caso literal do teorema de Moser

A inclinação meridional do projeto é \((P,Q)=(1,0)\), que corresponde a \((p_M,q_M)=(0,-1)\). Moser define sua cirurgia elementar com \(p_M\ne0\). Portanto, a recuperação de \(S^3\) deve ser tratada diretamente como preenchimento meridional, e não como aplicação literal do teorema de cirurgia não meridional. O cálculo \(\Delta=1\) permanece correto: o meridiano cruza a fibra uma vez.

### 3.2 Número racional de Euler e homologia infinita

A identidade \(|H_1|=6\Delta|e|\) é uma fórmula para a ordem finita da homologia. Para a cirurgia longitudinal \((0,1)\), temos \(\Delta=6\), \(H_1\cong\mathbb Z\) e \(e=0\). É incorreto tratar \(|H_1|\) como um número finito nessa situação. A conclusão \(e=0\) vem da apresentação de homologia da fibragem, e não da substituição de um “valor infinito” na fórmula de ordem.

### 3.3 Ordem dos parâmetros do nó

Moser exige \(r>s>0\), escrevendo o trevo como \(K(3,2)\). O projeto usa \(T(2,3)\). Como a fórmula relevante depende do produto \(rs=6\), a conversão para \(\Delta\) não muda. Para expressões de espaços lenticulares, manter a ordem de parâmetros e a convenção de orientação de Moser explícitas.

### 3.4 Sinal e orientação

A inclinação \(6\mu+\lambda\) foi confirmada para o trevo destro com o par periférico preferido. As expressões com sinal para o trevo espelhado podem inverter. As fórmulas de distância/interseção usam valor absoluto e não sofrem essa ambiguidade. A identificação de longitude na Etapa 519 já continha a ressalva correta de que homologia e centralidade, isoladamente, não identificam uma curva periférica geométrica; a fonte moderna oferece a confirmação independente da inclinação da fibra.

## 4. Correção editorial e de verificador

Foi corrigido em scripts/trefoil_dehn_filling_stage521.py um comentário contraditório: o meridiano cruza a fibra \((6,1)\) **uma vez**, não seis vezes, conforme o determinante \(|\det((1,0),(6,1))|=1\). A asserção numérica já estava correta.

A nota de convenção foi anexada ao diário da Etapa 521 e a bibliografia recebeu as referências de Hanselman–Rasmussen–Watson e Ni–Zhang, além do cotejo detalhado da notação original de Moser.

## 5. Conclusão

As fórmulas centrais das Etapas 518–524 e a identificação topológica da Etapa 553 são compatíveis com as fontes consultadas, desde que as conversões de convenção e as exceções acima sejam explicitadas. A fibra periférica \(6\mu+\lambda\), a multiplicidade \(|P-6Q|\), a fórmula de Euler para homologia finita e a tabela de geometrias estão sustentadas. O caso meridional é separado do domínio formal do teorema de cirurgia de Moser; o caso longitudinal tem \(e=0\); e o caso paralelo à fibra é redutível.

A auditoria não verifica por si só todos os cálculos cohomológicos das Etapas 531–551 nem substitui as demonstrações topológicas por testes de código. Nenhuma alegação de originalidade, prioridade ou exaustividade é feita.

## Próxima etapa

Etapa 558: auditoria cruzada das apresentações de Seifert e das extensões centrais nas cirurgias do trevo. Conferir, para cada regime \(1\leq\Delta\leq5\), \(\Delta=6\) e \(\Delta\geq7\), a correspondência entre os invariantes normalizados \((b;(\alpha_i,\beta_i))\), o número racional de Euler, a apresentação do grupo fundamental e a classe da extensão central; separar o que decorre da literatura do que foi demonstrado internamente.

## Homologação

CI aprovada: execução `49624371308`, job `verify` concluído com `success`. Foram executados o verificador de inclinações da Etapa 521 e o novo teste exato de conversão da convenção de Moser, distância à fibra, inclinação primitiva excepcional e casos de Euler racional.

