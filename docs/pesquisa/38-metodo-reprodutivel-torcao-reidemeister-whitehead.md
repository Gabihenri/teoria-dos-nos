# 38. Método reprodutível para torção de Reidemeister e Whitehead

**Estado:** síntese editorial de trabalho. A matriz editorial reserva este capítulo para um procedimento geral, exemplos e verificadores com escopo explícito. Não havia documento numerado 38 em \`docs/pesquisa/\`. A síntese usa os capítulos 20–22, 29, 32 e 37 e os registros AH.7.403, AH.7.405–406.

## 38.1. Dois invariantes, dois níveis de cálculo

A torção de Reidemeister com coeficientes locais é calculada a partir de um complexo celular acíclico após aplicar uma representação do grupo fundamental. A torção de Whitehead de uma equivalência homotópica \(f:K\to L\) é uma classe
\[
\tau(f)\in Wh(\pi_1(L))
=K_1(\mathbb Z[\pi_1(L)])/\langle\pm g\rangle.
\]
Os objetos estão relacionados, mas não são intercambiáveis. A avaliação por representações pode produzir invariantes de Reidemeister; não fornece automaticamente a classe integral de Whitehead.

O procedimento abaixo separa a construção topológica, a álgebra exata no anel de grupo, a redução do cone e a identificação da classe no grupo de Whitehead.

## 38.2. Entradas obrigatórias

Antes de calcular, registre:

1. os complexos CW finitos de origem e destino;
2. os grupos fundamentais e o homomorfismo induzido;
3. a identificação explícita dos anéis de grupo e a convenção para os geradores;
4. as bases celulares levantadas, orientações e escolhas de elevação;
5. as matrizes diferenciais e o mapa de cadeias;
6. a convenção de sinal para torção e a ordenação dos somandos do cone;
7. a descrição do grupo \(Wh(\pi)\), incluindo as unidades triviais e qualquer hipótese usada para identificar \(K_1\) com unidades.

Se uma dessas entradas não está fixada, o cálculo deve ser rotulado como condicionado à escolha correspondente. Não se deve “corrigir” uma diferença de convenção silenciosamente por inversão ou conjugação.

## 38.3. Construção do cone

Para um mapa de cadeias \(F:C_*(\widetilde K)\to C_*(\widetilde L)\), construa o cone com uma convenção declarada:
\[
\operatorname{Cone}(F)_n=C_n(\widetilde L)\oplus C_{n-1}(\widetilde K),
\qquad
d_n=\begin{pmatrix}d_L&F\\0&-d_K\end{pmatrix},
\]
com índices ajustados à graduação escolhida. Verifique diretamente \(d_{n-1}d_n=0\) e a compatibilidade de \(F\) com as diferenciais. Um cone acíclico é condição necessária para que sua torção esteja definida como torção de um complexo baseado acíclico.

A equivalência homotópica topológica deve ser sustentada por construção ou teorema independente. Um mapa de cadeias entre complexos livres não demonstra, sozinho, que o mapa celular original é uma equivalência.

## 38.4. Cancelamentos elementares auditáveis

Uma redução do cone deve registrar, em cada passo:

- a entrada escolhida como pivô;
- por que ela é uma unidade no anel de grupo, e não apenas um inteiro não nulo;
- as operações de linha e coluna e as matrizes de mudança de base;
- o subcomplexo elementar removido;
- o efeito da mudança de base em \(K_1\);
- o diferencial residual e seu grau.

Se o pivô é \(1\), o cancelamento elementar não introduz uma classe não trivial. Para um pivô geral \(u\in R^\times\), a contribuição depende do grau e da convenção de torção; deve ser registrada usando a regra de complexo elementar na referência adotada. A expressão final não pode ser inferida apenas do determinante de uma matriz sobre \(\mathbb C\).

## 38.5. Identificação em \(Wh(\pi)\)

Depois da redução a um complexo elementar
\[
0\longrightarrow R\xrightarrow{u}R\longrightarrow0
\]
concentrado nos graus \((n,n-1)\), a convenção Davis–Kirk usada nos registros AH dá a contribuição \((-1)^{n-1}[u]\in K_1(R)\). A passagem ao grupo de Whitehead elimina as classes das unidades triviais \(\pm g\), \(g\in\pi\).

A identificação final pode exigir:
- prova de que \(K_1(R)\) é descrito pelas unidades consideradas;
- controle de \(SK_1(R)\);
- determinação do subgrupo residual imposto por um quadrado de Milnor;
- uma base integral, e não apenas uma família de unidades independentes;
- cálculo do índice/saturação do subgrupo gerado.

Sem essas etapas, informe o representante em \(K_1(R)\), ou no subgrupo explicitamente identificado, e não o apresente como coordenadas numa base integral de todo \(Wh(\pi)\).

## 38.6. Exemplo A: \(L(7,1)\to L(7,2)\)

O registro AH.7.403 parte do mapa de cadeias de AH.7.401, com
\[
R=\mathbb Z[t]/(t^7-1),\quad
F_1=F_2=1+t+t^4+t^5,\quad F_3=t-t^3+t^5.
\]
O cone correto é reduzido por três cancelamentos com pivôs \(1\), e o diferencial residual é \(F_3\) nos graus \((4,3)\). Um inverso integral explícito é
\[
F_3^{-1}=t^2-t^3+t^4-t^5+t^6.
\]
Pela convenção fixada, \(\tau(f)=[F_3]^{-1}\). A identidade ciclotômica documentada é
\[
F_3(\zeta_7)=\zeta_7^3\alpha^{-2}\beta^{-1},
\quad
\alpha=\zeta_7+\zeta_7^{-1},\quad
\beta=\zeta_7^2+\zeta_7^{-2}.
\]
Eliminando a raiz da unidade no quociente de Whitehead, resulta \(\tau(f)=\alpha^2\beta\). Na base integral \((\eta_1,\eta_2)\) do capítulo 29, com \(\eta_1=\alpha\beta^{-1}\) e \(\eta_2=\beta^3\), as coordenadas são \((2,1)\).

O script \`simulacoes/torcao_whitehead_lens_7.py\` verifica por aritmética simbólica exata as identidades de cadeia, os cancelamentos, o inverso de \(F_3\) e a identidade ciclotômica. O registro declara execução local concluída; não se deve confundir isso com uma CI remota.

## 38.7. Exemplo B: \(L(11,1)\to L(11,3)\)

O registro AH.7.405 constrói o mapa para multiplicador \(a=2\), com \(3\cdot2^2\equiv1\pmod{11}\), e obtém
\[
F_3=t^9-t^7+t^5-t^3+t,\qquad
\tau(f)=[F_3]^{-1}.
\]
AH.7.406 dá a avaliação ciclotômica
\[
F_3(\zeta_{11})=
\zeta_{11}^5\alpha_1^{-3}\alpha_2^{-2}
\alpha_3^{-2}\alpha_4^{-2}\alpha_5^{-1},
\quad \alpha_k=\zeta_{11}^k+\zeta_{11}^{-k}.
\]
A condição residual e as coordenadas \((2,3,4,1)\) foram obtidas no sub-reticulado explícito gerado pelas unidades ciclotômicas listadas. **Não foi demonstrado que esse sub-reticulado seja o grupo completo de unidades reais nem uma base integral de todo \(Wh(C_{11})\).** Portanto, essas coordenadas não devem ser chamadas coordenadas globais de Whitehead.

O script de \(C_{11}\) e os registros AH relatam verificações algébricas exatas locais; a execução remota de CI não é alegada aqui. A unidade \(F_3\) e seu inverso não resolvem, por si sós, a identificação integral do grupo de Whitehead.

## 38.8. Protocolo de verificação reproduzível

Um relatório de cálculo deve conter, no mínimo:

1. **Verificação de dados:** conferir parâmetros, coprimalidade e congruências topológicas.
2. **Verificação de cadeia:** reduzir cada \(d_{i-1}d_i\) e \(d'_iF_i-F_{i-1}d_i\) no anel \(\mathbb Z[t]/(t^p-1)\).
3. **Verificação do cone:** gerar as matrizes com a convenção de sinais declarada e testar \(d^2=0\).
4. **Auditoria de cancelamentos:** verificar cada identidade de seção, pivô unitário, mudança de base e diferencial residual.
5. **Unidade residual:** fornecer inverso explícito e verificar \(uu^{-1}=1\) no anel de grupo.
6. **Avaliação ciclotômica:** reduzir identidades em \(\mathbb Z[t]/(\Phi_p(t))\), sem ponto flutuante.
7. **Quociente de Whitehead:** eliminar apenas unidades triviais justificadas e demonstrar a base integral/saturação antes de publicar coordenadas globais.
8. **Reprodutibilidade:** registrar versão do código, dependências, comando, saída, hash do commit e se a execução foi local ou CI.
9. **Auditoria independente:** separar o certificado computacional da prova matemática e da realização topológica.

Um verificador que testa um número finito de exemplos não prova uma classificação para todos os parâmetros. Uma identidade simbólica exata prova a identidade codificada, não a correção das escolhas topológicas que produziram suas entradas.

## 38.9. Limites e problemas abertos

- \(SK_1(\mathbb Z[C_p])\) e a identificação integral de \(K_1\) precisam ser tratados em cada caso, não presumidos.
- A existência de uma unidade residual não prova que as unidades escolhidas geram todo \(Wh(C_p)\).
- O exemplo \(C_{11}\) ainda não tem base integral global de Whitehead certificada neste acervo.
- Os resultados de \(C_{15}\), incluindo AH.886 no seu escopo estrito, não identificam automaticamente a torção da colagem topológica original.
- A escolha de convenção pode inverter a classe; comparações entre fontes devem transportar sinais, bases e ações de automorfismos explicitamente.
- A extensão para famílias gerais exige construir os mapas celulares e cones correspondentes, não apenas extrapolar padrões dos casos \(p=7,11\).

## 38.10. Proveniência e estado epistemológico

- **Demonstrado neste capítulo:** a lógica do protocolo, as verificações que devem ser feitas e a distinção entre as classes de invariantes.
- **Resultados herdados:** os cancelamentos e a classe \(\alpha^2\beta\) no caso \(C_7\), registrados em AH.7.403; a unidade e a expressão ciclotômica do caso \(C_{11}\), registradas em AH.7.405–406.
- **Verificado computacionalmente:** identidades exatas relatadas nos scripts AH de \(C_7\) e \(C_{11}\); este capítulo não reivindica uma nova execução de CI.
- **Condicional:** interpretação em \(Wh(C_p)\) depende da identificação de \(K_1\), \(SK_1\), unidades residuais e bases integrais declaradas.
- **Em aberto:** base global integral em \(C_{11}\), extensão geral e a colagem original \(C_{15}\).

### Referências

- James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, especialmente §§11.3 e 11.6, definições de torção do cone, regra para complexos elementares e teorema para espaços lens.
- John Milnor, “Whitehead Torsion”, *Bulletin of the American Mathematical Society* 72 (1966), 358–426.
- K. Reidemeister, “Homotopieringe und Linsenräume”, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 11 (1935), 102–109.
