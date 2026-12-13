---
name: "video-anuncio-explicativo-vertical"
description: "Use quando o usuário pedir um vídeo vertical curto de anúncio/explicativo de produto no estilo 3D de joguinho, com legenda palavra por palavra, setas vermelhas e revelação do produto no fim."
---

# Vídeo de anúncio explicativo vertical (estilo 3D de joguinho)

Referência analisada: vídeo de ~32 s, 9:16, em português do Brasil, vendendo um kit 3 em 1 de barbeador/aparador. Estrutura de "problema, jeito errado, solução, benefícios, produto, urgência".

## Antes de começar, perguntar (uma pergunta curta, só o que faltar)
- Produto e foto dele (PNG com fundo transparente, se possível; sem foto, perguntar).
- Dor principal do público e 3-4 benefícios.
- Preço ou oferta, se for mostrar.
- Voz em off: tom (casual, "tu/você") e se há voz ou locução pronta.

## Estrutura de roteiro (~80-90 palavras para 30 s)
1. Gancho (0-4 s): mostra o problema de perto, exagerado, com legenda já na tela.
2. Jeito errado (4-14 s): 3-4 passos mostrando o que dá errado. Etiquetas vermelhas apontando o defeito ("IRRITA", "TODA HORA"). Um X vermelho redondo no canto superior direito quando algo é ruim.
3. Virada (14-17 s): "Joga fora" / "Primeiro" e apresenta a solução com título em cima.
4. Benefícios (17-26 s): um benefício por cena, cada um com um objeto limpo, centralizado e uma etiqueta azul ou verde ("GIRA E TROCA", "RECARREGÁVEL", "COMPRA UMA VEZ"). Check verde no canto quando resolve.
5. Fechamento (26-32 s): foto do produto/kit em cartão branco com borda, nome em cima, etiqueta amarela de preço ($) no canto, e frase de urgência ("os estoques estão voando").

## Ritmo
- Um corte ou mudança visual a cada 1-3 s (a referência tem ~17 cortes em 32 s).
- Dentro da cena, sempre há movimento: zoom lento, objeto girando, etiqueta aparecendo com salto curto, ponto de destaque pulsando.
- Metáfora visual simples quando ajuda (gramado = pelos: cortar a grama mostra "aparar" e "deixar liso").

## Legenda (elemento mais importante)
- Parte inferior, a ~70-75% da altura, centralizada, 2-3 palavras por vez, trocando no tempo da fala.
- Fonte sans-serif pesada, caixa alta, branca com contorno preto grosso; a palavra-chave da frase em amarelo.
- Legenda sincronizada com o áudio (usar o tempo de cada palavra da locução).

## Elementos gráficos
- Etiqueta pílula: caixa alta, fonte pequena e negrito, vermelha para problema, azul para recurso, verde para ganho; linha fina ligando ao ponto do objeto.
- Título de cena no topo: cinza pequeno ("TROCAR DE CABEÇA") ou azul-marinho grande com a segunda linha em azul vivo ("MÁQUINA / 3 EM 1").
- Ícones nos cantos superiores: X vermelho, check verde, relógio.
- Fundos: azulejo ciano pastel (banheiro) para o problema, degradê cinza-azulado de estúdio para produto, verde-grama com terra para metáfora.
- Objetos: formas arredondadas e lisas, poucas texturas, sombra suave no chão; personagem de massinha simples (cabeça redonda, camisa azul).

## Execução neste ambiente
- Não há motor 3D nem internet para instalar pacotes. Simular o visual 3D com cenas em HTML/CSS/canvas filmadas no Chrome (passo de relógio e capturas JPEG) ou com OpenCV, usando as fotos de produto do usuário. Dizer ao usuário que o resultado é 2.5D estilizado, não render 3D de verdade.
- Voz: gerar com a ferramenta de síntese de voz conectada (pt-BR) e usar os tempos das palavras para as legendas. Sem voz disponível, entregar vídeo com legenda e pedir a locução.
- Renderizar um arquivo por cena, mesmo tamanho (1080x1920), 30 fps, mesmo codec; juntar com concat sem recodificar e colocar o áudio por último. Olhar 3-4 quadros em tamanho cheio antes do render completo.
- Entregar o .mp4 com SendUserFile.

## Cuidados
- Anúncio com produto real: não inventar preço, estoque ou promessa de resultado que o usuário não passou.
- Tema íntimo (higiene, corpo): manter o desenho estilizado e não explícito.