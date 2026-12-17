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


## 6. Cruzamento com a versão HTML oficial do arXiv

Na leitura independente da versão HTML oficial de arXiv:2606.22410v1, a subseção 5.6 confirma textualmente:
- linhas HTML 1245–1247: os doze estados diretamente redutíveis, a existência de três tipos, a uniformidade em todo estado residual Z, e a sequência RII seguida de kinks R1;
- linhas 1248–1258: Tipo I, um RII e cadeia R1; seed suavizado, no máximo dois crossings de clasp e no máximo um loop adicional;
- linhas 1260–1267: Tipo III, dois RII; nenhum crossing de clasp permanece e no máximo um loop adicional;
- linhas 1252 e 1257: o exterior permanece intacto nos tipos I e II; linha 1263 afirma o mesmo para o tipo III;
- linhas 1267–1271: fechamento da estimativa uniforme do cap.

A versão HTML substitui os desenhos por marcadores [Uncaptioned image]; portanto, ela fortalece a confirmação textual, mas não acrescenta a informação gráfica necessária para preencher crossing IDs, rotações cíclicas ou filmes PD. A transcrição geométrica continua bloqueada pelo mesmo motivo, sem refutar G1.

**Fonte:** https://arxiv.org/abs/2606.22410, versão HTML oficial, §5.6, linhas HTML 1242–1271.


## 7. Reinspeção dos arquivos de imagem vinculados à versão HTML oficial

**Correção importante da seção 6:** embora o texto extraído do HTML mostre os rótulos [Uncaptioned image], os links de imagem associados são acessíveis individualmente. A inspeção visual dos arquivos vinculados recuperou os desenhos esquemáticos reais. Portanto, a afirmação anterior de que a versão HTML não acrescentava informação gráfica era excessivamente forte.

Imagens oficiais abertas:
- G1_1.png: https://arxiv.org/html/2606.22410v1/G1_1.png — desenho do plantio local; exibe as quatro pernas orientadas, a região circular e os dois arcos internos associados à máquina.
- G1_2.png: https://arxiv.org/html/2606.22410v1/G1_2.png — máquina plantada com as duas regiões de clasp e o bloco residual Z.
- G1_3.png: https://arxiv.org/html/2606.22410v1/G1_3.png — configuração intermediária simplificada do plantio, com as pernas e a conexão interna na região circular.
- G1_4.png: https://arxiv.org/html/2606.22410v1/G1_4.png — resultado esquemático do primeiro padrão de redução.
- G1_5.png: https://arxiv.org/html/2606.22410v1/G1_5.png — resultado esquemático do segundo padrão.
- G1_6a.png: https://arxiv.org/html/2606.22410v1/G1_6a.png — painel intermediário do terceiro padrão.
- G1_6b.png: https://arxiv.org/html/2606.22410v1/G1_6b.png — resultado final esquemático do terceiro padrão, com um círculo isolado.

### Leitura visual controlada

A comparação das imagens com o texto da subseção 5.6 confirma a correspondência qualitativa:
1. primeiro padrão: um RII e cadeia R1, com loop residual associado a um dos lados;
2. segundo padrão: um RII e cadeia R1, com a disposição espelhada do loop;
3. terceiro padrão: dois RII e cadeia R1, terminando no círculo isolado.

Os desenhos permitem reconhecer a topologia esquemática dos resultados e distinguir as três classes. Eles não rotulam crossing IDs, não apresentam rotações cíclicas explícitas, não indicam em cada cruzamento os quatro semiarcos com sobre/baixo e não enumeram todos os estados intermediários da cadeia de R1. Logo, não bastam para fabricar um certificado PD ou validar automaticamente cada movimento.

### Estado atualizado

- **Avanço real:** os painéis originais vinculados ao HTML foram recuperados e inspecionados; o bloqueio de acesso às figuras foi removido.
- **Ainda pendente:** transcrição combinatória independente de uma instância L=3, com convenções explícitas, e certificado relativo à fronteira para os movimentos RII/R1.
- **Conclusão permitida:** os desenhos corroboram visualmente os três padrões descritos pelos autores. Não se declara, ainda, uma verificação independente completa de G1.
