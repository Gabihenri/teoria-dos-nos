# Extração dos três padrões de redução G1 — leitura das páginas 41–42

**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, Proposition 5.12(G1), páginas impressas 41–42.  
**Escopo:** transcrição textual e esquemática dos três padrões; ainda não é certificado PD.

## 1. Dados comuns

O host tem \(n\) crossings e \(\ell\) componentes, com
\[
B_{\mathrm{host}}=3n+\ell-1.
\]
O bloco residual \(Z\) é arbitrário em \(Q_Z\), e os autores afirmam que cada padrão funciona uniformemente para todas as atribuições de sinais em \(Z\). Após o RII ou os RII indicados, os crossings residuais tornam-se kinks nugatórios removíveis por R1. O exterior do disco de plantio é declarado intacto.

## 2. Padrões e reduções

| Tipo | Condição nos clasps | RII | R1 | Limite declarado |
|---|---|---:|---|---|
| I | \(y_0=-y'_0\), \(y_{L+1}=y'_{L+1}\) | 1 | cadeia de kinks | \(B_I\le B_{\mathrm{host}}+5\) |
| II | \(y_0=y'_0\), \(y_{L+1}=-y'_{L+1}\) | 1 | cadeia de kinks | \(B_I\le B_{\mathrm{host}}+5\) |
| III | \(y_0=-y'_0\), \(y_{L+1}=-y'_{L+1}\) | 2 | cadeia de kinks | \(B_{II}\le B_{\mathrm{host}}-1\) |

### Tipos I e II

Depois do único RII:
- o crossing-semente foi suavizado;
- restam no máximo dois crossings de clasp;
- pode existir no máximo um loop adicional da máquina.

Assim,
\[
n_I\le n-1+2=n+1,\qquad \ell_I\le\ell+2,
\]
e
\[
B_I\le 3(n+1)+(\ell+2)-1=B_{\mathrm{host}}+5.
\]

### Tipo III

Depois dos dois RII:
- nenhum crossing de clasp permanece;
- existe no máximo um loop adicional da máquina.

Logo,
\[
n_{II}\le n-1,\qquad \ell_{II}\le\ell+2,
\]
e
\[
B_{II}\le 3(n-1)+(\ell+2)-1=B_{\mathrm{host}}-1.
\]

## 3. Cobertura combinatória

Os doze estados controlados da tabela de sinais já registrada se repartem em quatro estados por tipo:
- Tipo I: clasp esquerdo misto e direito igual;
- Tipo II: clasp esquerdo igual e direito misto;
- Tipo III: ambos os clasps mistos.

Os quatro estados com ambos os clasps iguais não pertencem a esta redução direta; são os estados bloqueados/exceptionais tratados em outras partes da proposição.

## 4. O que a figura efetivamente permite afirmar

A página 42 fornece um desenho do resultado esquemático de cada tipo e, com o texto da página 41, fixa o número de movimentos RII e a estimativa combinatória. A figura não fornece, por si só:
- identificadores individuais de crossings para uma instância \(L=3\);
- rotação cíclica completa em cada crossing;
- a sequência de todos os diagramas intermediários;
- uma lista de cada kink R1 para cada palavra de sinais \(Z\);
- um certificado mecânico de que os discos de suporte dos movimentos não encontram o exterior.

Esses itens devem permanecer pendentes ou ser derivados explicitamente a partir da figura e da definição da máquina; não podem ser preenchidos por suposição.

## 5. Estado epistemológico

- **Lido diretamente da fonte:** três padrões; condições de sinais; um/two RII; kinks R1; exterior intacto; estimativas \(B_{\mathrm{host}}+5\) e \(B_{\mathrm{host}}-1\).
- **Verificado combinatoriamente:** doze estados, quatro por classe.
- **Ainda não certificado:** transcrição PD detalhada para \(L=3\), sequência de estados intermediários e suporte geométrico ponto a ponto.
- **Não concluído nesta etapa:** validação integral da prova de G1 ou da isotopia G4.

