# Etapa 77 — Auditoria da base KWZ21a e dados de T_b — 14/12/2026

## 1. Identificação bibliográfica exata

A seção de referências de *Thin links and Conway spheres* identifica:

A. Kotelskiy, L. Watson and C. Zibrowius, “Database of Khovanov tangle invariants that are used in this paper and that were computed with kht++” (2021), designada KWZ21a.

URL indicada pelos autores:
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

A fonte é a base de dados original dos cálculos Khovanov usados no artigo. O artigo diz explicitamente que as orientações dos tangles e os dados brutos usados para fixar o δ absoluto estão nessa base.

## 2. Dados publicados para T_b

A Tabela 2 do artigo, página impressa 1519, apresenta:
\[
\widetilde{\mathrm{Kh}}(T_b)=
\left\{
\begin{array}{ll}
s_4(\infty):&
4\delta_-^{11/2}+12\delta_-^{9/2}+8\delta_-^{7/2},\\
s_4(4):&\delta_{|}^{3}+\delta_{|}^{4},\\
r_1(15/4):&\delta_{|}^{3}.
\end{array}
\right.
\]
e
\[
\Theta_{\mathrm{Kh}}(T_b)=\varnothing.
\]

A tabela também apresenta o diagrama de T_b, mas não imprime nele os nomes dos quatro endpoints nem o endpoint distinguido. A tabela, isoladamente, portanto, não resolve a identificação da marcação.

## 3. Relação com os dados kht++ recuperados anteriormente

A entrada exata recuperada do atlas kht++ para T_b é:
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
com orientação superior 1,1.

Para T4_1:
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
com orientação superior 1,0.

A reconstrução Morse e o grafo de endpoints foram registrados nas Etapas 72 e 73. Os emparelhamentos resultantes são:
- T4_1: T0—T1 e B0—B1;
- T_b: T0—B0 e T1—B1.

Os rótulos T0,T1,B0,B1 são posições do retângulo de entrada kht++, não rótulos publicados dos punctures de KWZ21a.

## 4. Acesso à base e limite desta etapa

A referência bibliográfica e o endereço exato foram confirmados no artigo. A página remota do atlas não respondeu nas tentativas de acesso realizadas nesta etapa. Portanto, não afirmamos ter recuperado novamente o conteúdo HTML integral nem os metadados de orientação que não estão visíveis na Tabela 2.

Os dados de entrada e orientação superior do atlas já haviam sido recuperados em etapa anterior e estão preservados no diário. A indisponibilidade atual da página não invalida esses registros anteriores, mas impede uma nova inspeção independente nesta etapa.

## 5. Consequência matemática

A comparação agora tem três níveis distintos:

1. **Dados combinatórios de entrada:** palavras Morse kht++ e orientação superior.
2. **Dados de fronteira reconstruídos:** cortes, orientações de strands e emparelhamentos dos quatro endpoints.
3. **Dados geométricos ainda faltantes:** qual endpoint é o primeiro/distinguido na parametrização KWZ21a, a orientação do círculo e a identificação dos arcos a,b,c,d com as posições do retângulo.

Os slopes publicados de T_b — infinity, 4 e 15/4 — oferecem um teste futuro para qualquer matriz de mudança de marcação. Não determinam a matriz por si sós, pois não temos ainda uma correspondência estabelecida entre as curvas e as bases de slopes das duas apresentações.

Não se deve ajustar uma transformação de Möbius apenas para fazer os slopes coincidirem: isso seria circular sem a identificação geométrica independente.

## 6. Próximo passo

A próxima investigação deve reconstruir a convenção de orientação diretamente a partir do diagrama publicado da Tabela 2 e da entrada kht++, e procurar uma cópia arquivada ou versão acessível da página KWZ21a. Em paralelo, deve-se formalizar a ação de mudança do puncture distinguido na esfera quatro-pontuada e testar as possíveis mudanças de marcação contra o conjunto de slopes da Tabela 2, sem escolher uma delas apenas por ajuste numérico.

## 7. Fontes

- Kotelskiy, Watson, Zibrowius, *Thin links and Conway spheres*, Tabela 2 e referência KWZ21a: https://doi.org/10.1112/S0010437X24007152
- Base KWZ21a, URL citada pelos autores: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Atlas kht++ e documentação: https://github.com/cbz20/khtpp

## 8. Classificação

- **Confirmado na fonte primária:** referência e endereço KWZ21a.
- **Confirmado na Tabela 2:** invariantes e thin filling space de T_b.
- **Recuperado em etapa anterior:** palavras Morse e orientações superiores de T4_1 e T_b.
- **Não determinado:** identificação dos endpoints kht++ com os labels punctures/arcos da parametrização KWZ21a.
- **Não determinado:** matriz da rotação de pi/2.
- **Não demonstrado:** transformação 0→4 como quatro twists positivos.

Sem alegação de novidade. A investigação continua dependente da recuperação da marcação geométrica original.
