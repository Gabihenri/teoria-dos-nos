# Etapa 298 — Grupo de automorfismos e núcleo da ação periférica — 15/12/2026

## Objetivo
Calcular a lei de composição do grupo de automorfismos combinatórios da triangulação semissimplicial de oito tetraedros, identificada na Etapa 297, e determinar o núcleo da ação sobre H1 da cúspide knot-strand.

## Método
O script scripts/borromean_semisimplicial_automorphism_group.py reconstrói os oito automorfismos por propagação das 192 sementes possíveis. Para mapas f,g, a composição é calculada fibra a fibra:
- tetraedros: (f∘g)(t)=f(g(t));
- vértices locais: (f∘g)_t = f_{g(t)} ∘ g_t.
A partir da composição, constrói a tabela de Cayley e calcula ordens dos elementos, comutatividade e a representação em H1 induzida pelas matrizes da Etapa 297.

## Resultado
O grupo tem ordem 8 e não é abeliano. O perfil das ordens dos elementos é:
[
1, 2, 2, 2, 2, 2, 4, 4.
]
Portanto, é o grupo diedral do quadrado, de ordem 8, denotado aqui por D8.

Foram encontrados geradores r (índice 6 na enumeração canônica) e s (índice 2) com relações:
[
r^4=1,qquad s^2=1,qquad srs=r^{-1}.
]
Os índices são apenas identificadores determinísticos da enumeração lexicográfica, não nomes geométricos intrínsecos.

## Ação periférica
A representação em H1 da cúspide knot-strand tem imagem:
[
{I_2,-I_2}cong C_2.
]
O núcleo tem quatro elementos, índices [0,1,6,7], perfil de ordens (1,2,4,4), e é cíclico:
[
ker(ho)=langle ranglecong C_4.
]
Assim, o núcleo é precisamente o subgrupo de rotações. A classe de reflexão s atua por (-I_2) e satisfaz srs=r^{-1}. A aplicação para {I₂,-I₂} foi verificada como homomorfismo.

Quatro elementos do grupo trocam as duas cúspides crossing-circle.

## Interpretação
A simetria combinatória do complexo não é um grupo abeliano de oito elementos: é D8. A ação periférica detecta apenas o quociente C2, enquanto as rotações de ordem quatro ficam invisíveis em H1 da cúspide knot-strand.

Isso refina a Etapa 297: o grupo tem uma rotação de ordem quatro que preserva cada ciclo periférico em homologia e uma classe de reflexões que reverte simultaneamente meridiano e longitude.

## Limites
- A classificação é do grupo simplicial do complexo de emparelhamento especificado, não do grupo completo de homeomorfismos do complemento.
- As matrizes atuam em H1 na base (mu_s,lambda_s), não na apresentação de pi1 com caminhos-base marcados.
- Não há identificação com m1,m2,m3 de Meilhan.
- Não se infere que cada automorfismo seja realizado por isometria hiperbólica ou por simetria visível do diagrama.

## Auditoria
A primeira execução integral após inserir o verificador do grupo passou antes da inclusão dos dados explícitos dos geradores. A versão final ampliada foi executada novamente; a saída confirmou D8, núcleo C4, índices [0,1,6,7], geradores (6,2) e as relações diedrais. Run 49472746756: success.

## Arquivos
- Verificador: scripts/borromean_semisimplicial_automorphism_group.py
- Certificado: certificados/borromean_semisimplicial_automorphism_group_stage298.json
- Workflow: .github/workflows/python-tests.yml

## Próxima etapa
Etapa 299: analisar a ação de r e s no nível do complexo orientado, não apenas em H1: determinar sinais induzidos nas faces triangulares do link cusp, a orientação global da superfície periférica e a ação em ciclos representativos. Isso permitirá distinguir reversão simultânea em H1 de preservação ou reversão da orientação da superfície.
