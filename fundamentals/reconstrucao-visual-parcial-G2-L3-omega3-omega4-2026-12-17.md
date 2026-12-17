# Reconstrução visual parcial de G2 para L=3 — figuras omega_3 e omega_4

Data: 2026-12-17  
Fonte primária: Carmi & Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, G2, figuras `omega_3.png` e `omega_4.png`.

## Escopo desta inspeção

As figuras oficiais `omega_3.png` e `omega_4.png` foram abertas e comparadas visualmente. As figuras `omega_1.png` e `omega_5.png` não ficaram acessíveis no visualizador usado nesta sessão. Portanto, esta nota registra apenas o que é observável nas duas imagens intermediárias e não tenta completar a transcrição do diagrama inteiro.

## Observações visuais seguras

1. As duas figuras mostram o mesmo arranjo exterior: dois fios verticais orientados para cima, um à esquerda e outro à direita, ligados pela região central sinuosa.
2. A região central conserva a mesma sequência aparente de ramos e as mesmas setas de orientação nas duas figuras.
3. As diferenças visuais concentram-se nas vizinhanças circuladas em verde, junto aos dois fios verticais:
   - em `omega_3.png`, a vizinhança esquerda contém um pequeno trecho tracejado/oculto na parte inferior; a vizinhança direita apresenta uma pequena volta/retorno junto ao ramo superior;
   - em `omega_4.png`, a vizinhança esquerda apresenta um pequeno retorno junto à extremidade inferior; a vizinhança direita apresenta uma volta compacta no ramo superior.
4. A legenda matemática da fonte associa a passagem `omega_3 -> omega_4` à etapa `2 × R1`. Isso é compatível com a leitura de que os dois laços locais são removidos, um em cada extremidade, mas a inspeção raster isolada não permite atribuir com segurança crossing IDs, sinais locais ou a ordem de passagem por cada ramo.

## O que ainda não pode ser certificado

- correspondência inequívoca entre cada pequeno laço visível e o crossing extremo (z_L) ou (z_R);
- over/under em cada cruzamento durante o movimento;
- rotação cíclica dos quatro semiarcos em cada crossing;
- discos de suporte explícitos para cada R1;
- transcrição PD/DT ou Gauss completa;
- verificação independente de que as duas remoções são movimentos R1 válidos no diagrama orientado.

## Protocolo de transcrição para a próxima etapa

Para cada crossing local, registrar antes e depois:
- identificador provisório e posição (extremo esquerdo/direito);
- quatro semiarcos na ordem cíclica;
- par de semiarcos que pertence ao mesmo fio;
- relação over/under;
- orientação de cada semiarco;
- sinal do crossing na convenção da fonte;
- disco local contendo apenas o crossing e o laço a remover;
- fronteira do disco e fios que a atravessam.

A transcrição só será promovida a certificado quando `omega_1`, `omega_3`, `omega_4` e `omega_5` puderem ser comparadas e os dados combinarem com os movimentos (2R3), (2R1) e (R2) descritos no texto.

## Conclusão provisória

A comparação visual parcial sustenta a localização das duas simplificações R1 nas extremidades do desenho intermediário. Ela não é suficiente para reconstruir os crossing IDs ou certificar geometricamente G2. A sequência formal do artigo continua sendo a fonte da afirmação (2R3+2R1+R2); esta nota é uma inspeção visual auxiliar, não uma nova prova.


## Aditamento após acesso direto às figuras oficiais (revisão)

Em consulta posterior ao HTML oficial, as figuras `omega_3.png` e `omega_4.png` foram abertas diretamente. Esta inspeção permite corrigir e precisar a descrição visual anterior:

- Em `omega_3`, as duas regiões verdes ainda contêm pequenas voltas locais junto aos dois fios verticais.
- Em `omega_4`, essas voltas foram removidas: à esquerda resta uma pequena extremidade/curva de retorno sem o laço anterior; à direita a pequena volta superior desaparece.
- A parte central do desenho permanece visualmente inalterada entre as duas figuras.
- A legenda textual da fonte identifica precisamente esta transição como (2\times R1), depois da transição anterior (2\times R3).

**Limite da leitura:** os desenhos são esquemáticos e não trazem identificadores de crossing nem uma codificação explícita dos quatro semiarcos. A comparação visual confirma a alteração local esperada para dois R1 no nível ilustrativo, mas não determina sozinha os discos de suporte nem uma prova combinatória formal dos movimentos.

A fonte também mostra explicitamente que o estado inicial e o final da sequência são rotulados, respectivamente, por
[
([s,s;s,s];Z=(s,s,s))
quad\longrightarrow\quad
([s,s;s,s];Z=(-s,s,s)).
]
Assim, o estado final tem um sinal oposto e dois sinais (s) para (L=3), conforme a descrição algébrica geral em G2.

**Correção de rastreabilidade:** os resultados de imagem obtidos nesta inspeção correspondem a `omega_3.png` e `omega_4.png`; não se deve inferir que `omega_1.png` ou `omega_5.png` foram visualmente inspecionadas. A nota permanece parcial.
