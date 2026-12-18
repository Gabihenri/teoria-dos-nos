# AH.7.610 — inspeção da representação HTML e dos painéis originais G2

**Data:** 17/12/2026  
**Fonte-alvo:** Carmi–Cohen, arXiv:2606.22410v1, §5.6, (G2) Exceptional collapse.  
**Escopo:** localizar e examinar os objetos gráficos explicitamente referenciados pelo HTML oficial, sem inferir resolução binária ou hash não obtidos.

## 1. Avanço de acesso

Nesta etapa foi possível abrir:
- PDF oficial v1: `https://arxiv.org/pdf/2606.22410v1` (62 páginas na versão consultada);
- HTML oficial v1: `https://arxiv.org/html/2606.22410v1`.

O HTML fornece referências separadas aos arquivos gráficos usados na conversão:
- `omega_1.png`;
- `omega_3.png`;
- `omega_4.png`;
- `omega_5.png`.

O texto HTML de §5.6(G2) descreve explicitamente os dois crossings extremos distintos, os movimentos R3 nos extremos, os R1 subsequentes e a inserção do par R2. Em seguida, identifica a ilustração L=3 como uma sequência (2\times R3), (2\times R1), (R2).

Os objetos `omega_3.png` e `omega_4.png` foram abertos diretamente pela rota HTML oficial:
- `https://arxiv.org/html/2606.22410v1/omega_3.png`;
- `https://arxiv.org/html/2606.22410v1/omega_4.png`.

Isso confirma que a versão HTML expõe painéis gráficos individuais, em vez de obrigar a análise a depender exclusivamente de recortes de tela do PDF. Os dois painéis exibem os círculos verdes em torno das regiões extremas esquerda e direita.

## 2. O que os painéis permitem afirmar

**Observação visual direta:** os dois painéis apresentam duas regiões destacadas, uma em cada extremidade do desenho. Em ambos, há traços que entram e saem das regiões circulares, além de setas de orientação desenhadas à mão.

**Não transcrito:** a inspeção visual ainda não permite identificar sem ambiguidade seis portos individualizados em cada disco, a ordem cíclica completa, a identidade de cada ramo, o over/under de cada par, os sinais orientados e a correspondência porto a porto entre before/after.

**Limite dos círculos:** os círculos verdes indicam regiões de interesse, mas não constituem, por si só, uma especificação matemática de fronteira de disco. A ausência de arcos ou crossings adicionais no interior de cada disco também não está certificada apenas pelo desenho.

## 3. Proveniência técnica — o que foi e não foi obtido

| Elemento | Estado |
|---|---|
| PDF oficial v1 acessível | confirmado |
| HTML oficial v1 acessível | confirmado |
| URLs individuais de omega_3 e omega_4 | confirmadas |
| Visualização direta de omega_3 e omega_4 | confirmada |
| Nomes omega_1 e omega_5 no HTML | confirmados |
| Download binário local dos PNGs | não obtido |
| Dimensões em pixels / resolução nativa | unknown |
| SHA-256 dos PNGs | não calculado |
| Tipo de objeto vetorial | não aplicável aos PNGs visualizados; vetores-fonte ainda unknown |
| Arquivo-fonte TeX e pacote e-print | não obtidos |

A tentativa de download local dos PNGs não foi concluída nesta sessão. Portanto, não registramos hash, dimensões em pixels, perfil de cor ou metadados binários. A visualização pelo navegador não substitui a aquisição do arquivo bruto.

## 4. Consequência para a auditoria G2

A hipótese de que o HTML oficial expõe imagens individuais foi confirmada. Isso é um avanço concreto na proveniência visual: os painéis omega_3 e omega_4 podem ser referenciados diretamente e não dependemos apenas da captura de páginas inteiras do PDF.

Entretanto, a etapa não fecha a transcrição geométrica. Os dados combinatórios necessários para alimentar os verificadores AH.7.599–AH.7.602 continuam ausentes. Não foi criado certificado, nem se alterou o estado do template.

**Veredito:** sequência esquemática e localização dos dois discos confirmadas pela fonte HTML; correspondência geométrica detalhada dos portos e validade independente de cada R3 ainda não demonstradas. G2 permanece não homologada e não refutada.

## 5. Próxima etapa — AH.7.611

1. Tentar obter os PNGs por rota compatível e registrar bytes, dimensões e SHA-256.
2. Consultar o HTML e seus metadados para descobrir se há links de origem ou referências ao pacote TeX.
3. Se os PNGs forem obtidos, fazer ampliação sem reamostragem e criar uma folha de anotação separada, sem alterar o original.
4. Marcar os portos como candidatos (não como fatos) e associar cada marca a coordenadas e evidência visual.
5. Manter `unknown` para qualquer identidade, crossing ou sinal que não possa ser decidido pela imagem.
