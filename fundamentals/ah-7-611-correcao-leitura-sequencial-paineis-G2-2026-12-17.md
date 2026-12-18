# AH.7.611 — correção da leitura sequencial dos painéis G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, HTML oficial, §5.6, (G2), ilustração L=3.

## 1. Correção necessária

A leitura do HTML e da sequência de inclusões gráficas estabelece inequivocamente:

\[
\omega_1 \xrightarrow{2\times R3} \omega_3 \xrightarrow{2\times R1} \omega_4 \xrightarrow{R2} \omega_5.
\]

O HTML coloca omega_1 sob a legenda do estado inicial ((s,s;s,s); Z=(s,s,s)), associa omega_3 à seta 2×R3, omega_4 à seta 2×R1 e omega_5 ao estado final ((s,s;s,s); Z=(-s,s,s)).

**Correção da interpretação anterior:** omega_3.png e omega_4.png não são, respectivamente, os discos esquerdo e direito. São os diagramas globais imediatamente após as duas operações R3 e após as duas operações R1. Os dois círculos verdes aparecem como destaques das regiões extremas em cada estado intermediário. A interpretação anterior de cada arquivo como uma operação local independente fica revogada.

## 2. Evidência visual diretamente acessível

Foram abertas diretamente as imagens oficiais:
- https://arxiv.org/html/2606.22410v1/omega_3.png
- https://arxiv.org/html/2606.22410v1/omega_4.png

Ambas mostram o diagrama global com dois círculos verdes, um à esquerda e outro à direita. A comparação visual é compatível com a sequência textual: as duas regiões extremas estão destacadas em ambos os estados intermediários, mas os desenhos não fornecem uma codificação explícita de seis portos individualizados por disco.

A abertura direta de omega_1.png e omega_5.png falhou no leitor utilizado nesta sessão. Isso não invalida a referência textual explícita no HTML nem permite concluir que os arquivos não existam.

## 3. Separação entre evidência e inferência

### Confirmado pelo HTML
1. Estado inicial rotulado ((s,s;s,s); Z=(s,s,s)).
2. Aplicação de duas operações R3.
3. Diagrama intermediário referenciado como omega_3.png.
4. Aplicação de duas operações R1.
5. Diagrama intermediário referenciado como omega_4.png.
6. Aplicação de uma operação R2.
7. Estado final rotulado ((s,s;s,s); Z=(-s,s,s)).

### Observado nas imagens
- Dois círculos verdes em posições extremas no diagrama global omega_3.
- Dois círculos verdes em posições extremas no diagrama global omega_4.
- Traçados e setas de orientação desenhados no diagrama.

### Ainda não demonstrado
- Delimitação topológica formal de cada disco local.
- Identificação inequívoca dos seis portos de cada R3.
- Correspondência de portos entre before/after.
- Identidades dos três strands e crossings AB, AC, BC em cada disco.
- Relação over/under completa e sinais recalculados.
- Ausência de arcos/crossings adicionais em cada disco.
- Correspondência exata entre o desenho e os dados estruturados exigidos pelos verificadores.

## 4. Efeito sobre AH.7.610

AH.7.610 continua correta ao afirmar que o HTML oficial disponibiliza referências individuais a painéis e que omega_3 e omega_4 exibem duas regiões verdes. Esta etapa corrige a interpretação funcional dos dois arquivos: são estados globais sequenciais, não imagens dos dois discos em separado.

A proveniência binária continua incompleta: não foram obtidos bytes locais, dimensões nativas ou hashes SHA-256. Não se deve inferir resolução original a partir da representação exibida no navegador.

## 5. Consequência para G2

A sequência global 2R3 → 2R1 → R2 e a contabilidade L=3: 3 → 1 → 3 são confirmadas pelo texto e pela ordenação das figuras no HTML. Isso não equivale a uma verificação independente dos dois filmes locais de Reidemeister III.

**Veredito:** G2 continua não homologada e não refutada. A hipótese de dois R3 locais nos extremos permanece consistente com a descrição dos autores, mas a transcrição independente de cada disco não está completa.

## 6. Próxima etapa — AH.7.612

1. Obter omega_1.png e omega_5.png por uma rota compatível, sem contornar controles.
2. Comparar os quatro estados da sequência como uma transformação global.
3. Estabelecer correspondência visual dos dois destaques extremos entre omega_3 e omega_4, sem confundir isso com portos formais.
4. Verificar se a fonte HTML fornece atributos de dimensão ou metadados de imagem.
5. Só depois elaborar uma anotação geométrica candidata, mantendo unknown nos campos sem suporte visual.
