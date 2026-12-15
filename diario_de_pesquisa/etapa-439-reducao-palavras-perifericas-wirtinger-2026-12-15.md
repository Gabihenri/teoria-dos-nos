# Etapa 439 — redução das palavras periféricas à apresentação de Wirtinger — 15/12/2026

## Objetivo
Aplicar às seis palavras baseadas da Etapa 438 as 670 substituições elementares de Tietze registradas no certificado da Etapa 318 e, em seguida, as marcações cíclicas de Nielsen da Etapa 330.

## Distinção lógica
O certificado Stage 318 foi produzido para outro alvo (a palavra da Etapa 314) e classifica a redução desse alvo como inconclusiva. Nesta etapa, não importamos essa conclusão. Reutilizamos exclusivamente a lista explícita de 670 substituições unitárias, que reduz a apresentação de 673 geradores aos três geradores g68, g665, g668. Cada uma das seis palavras é transformada pela sequência completa, e o verificador exige que nenhum outro gerador permaneça.

Depois, cada palavra é transportada pela marcação de Nielsen correspondente à componente já identificada: T1↔m2, T2↔m1, T3↔m3.

## Testes
Para cada par periférico, o certificado registra a palavra inicial, a palavra após as 670 substituições, a palavra final em m1,m2,m3, sua redução cíclica e testes de conjugação no grupo livre com o meridiano positivo e com a longitude preferencial e sua inversa.

## Limites
Conjugação livre é um teste suficiente, não necessário, para conjugação no grupo apresentado. Se as palavras não forem conjugadas livremente, isso não prova que não sejam conjugadas no grupo de Borromean: as relações de Wirtinger podem permitir conjugação adicional. A próxima etapa deverá usar explicitamente o quociente pelas relações e construir conjugadores ou certificados de inconclusividade.

**Status:** aguardando execução do verificador.
