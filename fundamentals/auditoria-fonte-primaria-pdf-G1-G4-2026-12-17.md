# Auditoria da fonte primária de G1 — PDF e disponibilidade dos diagramas

**Data:** 17/12/2026  
**Fonte:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, PDF de 62 páginas.

## 1. Correção do estado documental anterior

A fonte primária em PDF foi localizada em uma cópia pública do artigo (PDF da versão v1). Portanto, a formulação anterior de que não havia acesso à fonte em PDF deve ser refinada.

O PDF está disponível em:
- https://pdfs.assets.alphaxiv.org/2606.22410v1.pdf
- página de artigo: https://arxiv.org/abs/2606.22410

## 2. Inspeção visual das páginas relevantes

- **Página impressa 23 (página PDF 23, índice zero 22):** contém um esquema em três painéis da remoção do crossing-semente, da abertura do disco e da inserção do bloco de twist anti-paralelo. A figura esclarece a operação global de plantio.
- **Páginas impressas 39–40:** contêm a formulação de G0–G8 e a descrição textual da Proposition 5.12. A ausência de figuras locais nessas páginas não deve ser generalizada para a continuação da prova.
- **G1, páginas impressas 41–42:** a página 41 apresenta os três tipos de redução; a página 42 mostra os diagramas esquemáticos reduzidos. Os tipos I e II usam um RII e uma sequência de R1; o tipo III usa dois RII e uma sequência de R1. O texto declara que o exterior permanece intacto. As figuras mostram os resultados esquemáticos, mas não todos os estados intermediários nem uma codificação PD completa.
- **G4, página impressa 39:** identifica a face residual por double smoothing e afirma que ela é um twist anti-paralelo ordinário. A afirmação é textual; a página não fornece um filme de isotopia relativo à fronteira.

## 3. Consequência metodológica

A imagem de plantio da página 23 não deve ser confundida com uma prova visual dos cancelamentos de G1. Ela mostra como o twist é inserido no disco do crossing-semente, mas não especifica todos os crossing IDs, rotações cíclicas, sobre/baixo, sinais e sequências RII/R1 dos doze estados.

Assim, o bloqueio foi refinado:

- **Disponível:** PDF primário completo; esquema global de plantio; lista formal dos doze estados G1; três esquemas gráficos dos resultados de redução nas páginas 41–42; formulação textual de G4.
- **Ainda não transcrito:** crossing IDs para L=3, quatro semiarcos e rotações cíclicas, convenções completas de over/under/sinais, diagramas intermediários após cada RII e sequência individual de R1 para cada atribuição de sinais em Z.
- **Não disponível na fonte consultada:** um filme explícito de isotopia para G4.
- **Não inferir:** um PD completo ou uma rotação planar apenas a partir dos esquemas reduzidos e da lista de sinais.

## 4. Próxima ação legítima

Prosseguir com uma reconstrução combinatória a partir da definição 5.4, da convenção de estados da seção 5.1.2, do esquema de plantio da página 41 e dos três esquemas de redução da página 42, mantendo como unknown os dados locais não determinados pelas figuras. Separar claramente:
1. o que decorre da definição formal;
2. o que é legível na figura de plantio;
3. o que seria uma hipótese adicional sobre o desenho local;
4. o que só pode ser certificado após obter ou construir uma isotopia explícita.

A auditoria atual **não valida nem refuta** G1/G4. Ela confirma que a fonte contém diagramas esquemáticos dos três padrões G1, suficientes para orientar uma reconstrução, mas ainda não suficientes para um certificado combinatório completo sem transcrição independente dos detalhes locais.
