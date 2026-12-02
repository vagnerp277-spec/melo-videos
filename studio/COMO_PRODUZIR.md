# Estúdio de Reels — MELO Soluções Financeiras & Consórcio (@consorciomelo)

## Identidade
- Fundo creme #EBE6E0, verde-escuro #153427, dourado #CE9B3A (texto dourado #A87A22), vermelho de alerta #B3412F.
- Títulos em Lora (serifa, bold); apoio em Montserrat. Logo no topo (logo_full.png), símbolo (logo_mark.png) na cena final.
- Vertical 1080x1920, 30 fps, 20–28 s, trilha instrumental gerada por music.py.

## Fórmula (vem da análise da conta)
- Funciona: educativo (mitos, fatos, comparações com números), humor/identificação, resultado real. NÃO fazer post de oferta/preço/promoção (pior alcance).
- 0–3 s: gancho forte (pílula "PARE AGORA"/"VOCÊ SABIA" + título grande). 67–93% pulavam nos 3 s iniciais.
- Fim: CTA de comentário ("Comenta CONSÓRCIO/LANCE/EU/o número") — a conta tinha zero comentários.
- Sempre o aviso: contemplação por sorteio ou lance; há taxa de administração. Números = "exemplo ilustrativo".
- Não usar marca/logo Magalu no vídeo; não prometer contemplação garantida.

## Como renderizar
- Spec JSON com "disc" e "scenes" (dur + html usando classes de engine.html: kicker, h1, h2, p, hl, g, pill bad/good + ic, cta, list/item + n, mark, big, small; data-at = segundo de entrada, data-a = up|pop|left|zoom, data-hl, data-strike, data-pulse).
- `python3 render.py spec.json saida_sem_som.mp4` (precisa playwright + google-chrome + fontes Montserrat/Lora).
- `python3 music.py <duração> trilha.wav <seed>` e junte: `ffmpeg -i v.mp4 -i trilha.wav -c:v copy -c:a aac -shortest -movflags +faststart final.mp4`.
- Comprima para ~3 MB: `-c:v libx264 -b:v 950k -maxrate 1100k -bufsize 2000k`.
- Prévia de quadros: `python3 render.py spec.json prev frames 2.5,8,15` — sempre olhe antes de renderizar tudo.

## Publicação
- Vídeos ficam na raiz do repositório e são servidos em https://vagnerp277-spec.github.io/melo-videos/<arquivo>.
- fila.json = lista {data, arquivo, legenda, tema}. A tarefa diária das 7h publica o item com a data de hoje.

## TikTok (postagem manual pelo Vagner)
- Cada item da fila.json tem "legenda_tiktok": curta (1 linha + 5 hashtags), gancho direto, sem rodapé longo; inclua "(exemplo ilustrativo)" quando houver números.
- No TikTok ele adiciona uma música em alta pelo app. Os vídeos já têm trilha própria; ele pode baixar o volume dela.
