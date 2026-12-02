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
- Ao produzir uma nova semana, comece no dia seguinte à ÚLTIMA data que já está em fila.json (nunca repita uma data).

## TikTok (postagem manual pelo Vagner)
- Cada item da fila.json tem "legenda_tiktok": curta (1 linha + 5 hashtags), gancho direto, sem rodapé longo; inclua "(exemplo ilustrativo)" quando houver números.
- No TikTok ele adiciona uma música em alta pelo app. Os vídeos já têm trilha própria; ele pode baixar o volume dela.

## Checklist de gancho (aplicar em TODO roteiro antes de renderizar)
- Leia o roteiro como alguém que nunca viu o perfil: nos 2 primeiros segundos fica claro POR QUE vale assistir? Se não, corte ou reescreva o começo.
- A 1ª tela tem no máximo ~8 palavras grandes e uma promessa concreta (número, erro, mentira, dinheiro, tempo).
- Nada de logo/apresentação antes do gancho. Uma ideia por cena. CTA de comentário no fim.

## Versões dos campeões
- Toda semana, olhe os Reels dos últimos 30 dias: o de maior alcance (ou maior tempo médio assistido) ganha 1 versão nova na semana, com o mesmo tema e um gancho/abertura diferente (outro ângulo, outra pergunta, outro número). Nunca repita o mesmo texto.

## Carrosséis (2 por semana, terça e quinta às 12h)
- Formato que mais performou na conta ("5 fatos sobre consórcio" teve o maior alcance).
- Spec JSON com "slides" [{html, center?}] usando as classes de carrossel.html (kicker, h1, h2, p, g, r, hl, big, card, list/item, cta, small). 6–8 slides: capa com gancho, 1 ideia por slide, último slide com CTA + aviso de sorteio/lance e taxa de administração.
- `python3 render_carrossel.py spec.json pasta prefixo` gera JPEGs 1080x1350 (4:5). Salve em carrosseis/AAAAMMDD_tema_NN.jpg e o spec em studio/specs/.
- Acrescente em fila_carrossel.json: {data, tema, imagens:[caminhos relativos], legenda (gancho + CTA + mesmo rodapé)}.

## Narração com a voz do Vagner (ElevenLabs)
- Todos os Reels levam narração com a voz clonada "Vagner MELO": `python3 studio/narrar.py video.mp4 "texto" video_final.mp4` (precisa de acesso a api.elevenlabs.io). A chave fica no repositório PRIVADO vagnerp277-spec/melo-config, arquivo elevenlabs.txt: anexe com add_repo (access read), clone e rode `export ELEVENLABS_API_KEY=$(tr -d ' \n\r' < CAMINHO/melo-config/elevenlabs.txt)`. NUNCA imprima, copie para este repositório público, ou mostre a chave.
- O texto da narração acompanha o que aparece na tela, em linguagem falada e natural, 1ª pessoa ("Aqui é o Vagner…" só no fim, nunca no começo — o começo é o gancho). Ritmo ~2,3 palavras por segundo: para 23 s, ~50 palavras. Melhor ainda: gere a narração ANTES de renderizar, meça a duração e ajuste as durações das cenas do spec para cada trecho falado cair na cena certa (o vídeo não deve ficar parado no final).
- Termine com o CTA falado ("Comenta CONSÓRCIO que eu te mando uma simulação grátis"). Os avisos legais ficam na tela, não precisam ser falados.
- Se a API falhar (sem chave, sem créditos, erro), publique o vídeo SEM narração e avise o Vagner no resumo.

## Voz natural (atualizado 02/12)
- Configuração da voz: stability 0.32, style 0.45, speed 1.12 (já nos scripts).
- Escrever o texto como fala de conversa: "Primeiro, ... Segundo, ..." em vez de "Um: ... Dois: ...".
- Evitar frases curtas demais e muitos pontos finais; usar vírgulas e expressões como "olha só", "presta atenção", "e aí".
