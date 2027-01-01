# AH.7.760-C15 — decomposição em duas obstruções de cisão

**Data:** 2027-01-01  
**Estado:** redução estrutural/formulação matemática; sem CI própria identificada e sem conclusão sobre a cisão.

## Contexto e escopo

Nos modelos codificados M1–M3 e para os normalizadores canônicos considerados nas AH.751–AH.754, o núcleo da ação sobre os invariantes (V,T) foi descrito por
\[
K\cong H\times C_0,\qquad H=\operatorname{Hom}(V,T)\cong C_2^6,
\]
onde C_0 é a imagem residual de automorfismos do centro. A ação de C_0 sobre H é trivial nessa descrição. Não se estende essa afirmação automaticamente ao grupo integral original sem as hipóteses e identificações já fixadas.

Considere a extensão
\[
1\longrightarrow H\times C_0\longrightarrow E
\overset{\pi}{\longrightarrow}G\longrightarrow1.
\]
O subgrupo H é característico no núcleo K (é o fator de torção central identificado nas etapas anteriores), de modo que se pode formar o quociente E/H. Obtém-se
\[
1\longrightarrow C_0\longrightarrow E/H
\longrightarrow G\longrightarrow1.
\]

## Redução em duas etapas

1. **Obstrução no quociente:** se a extensão original admite seção s:G→E, então a composição com E→E/H fornece uma seção homomórfica G→E/H. Logo, a cisão da extensão original implica a cisão da extensão quociente por H.
2. **Obstrução residual em H:** mesmo que E/H→G admita uma seção, não se segue que essa seção se levante a E. Fixada uma seção no quociente, a extensão obtida sobre seu subgrupo imagem tem núcleo H. Como H é abeliano, a obstrução a uma seção nessa extensão é representada por uma classe de 2-cociclo no módulo H, com a ação induzida pela conjugação.

Assim, uma prova positiva requer tanto uma seção no quociente quanto o anulamento da obstrução residual em H. Uma prova negativa pode resultar da não cisão do quociente ou de uma classe residual não nula, desde que esta seja calculada e certificada.

## Limites

- A descrição K≅H×C0 está no escopo dos normalizadores canônicos e dos modelos codificados, não constitui classificação completa de Aut(N_v).
- O fator C0 pode ser infinito na descrição integral; a enumeração em um quociente finito não resolve automaticamente a extensão integral.
- A não trivialidade do fator de uma seção escolhida não prova que todas as seções falham.
- A AH.760 não decide cisão nem não cisão.

## Consequência operacional

As próximas etapas devem investigar separadamente (i) a extensão com núcleo C0 e (ii) a classe residual em H para uma seção do quociente, preservando os mapas e ações explícitos. A auditoria das execuções AH.757 e AH.759 continua independente desta redução.

