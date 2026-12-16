# Estúdio de Reels — MELO Soluções Financeiras & Consórcio (@consorciomelo)

## Identidade
- Fundo creme #EBE6E0, verde-escuro #153427, dourado #CE9B3A (texto dourado #A87A22), vermelho de alerta #B3412F.
- Títulos em Lora (serifa, bold); apoio em Montserrat. Logo no topo (logo_full.png), símbolo (logo_mark.png) na cena final.
- Vertical 1080x1920, 30 fps, 20–28 s, trilha instrumental gerada por music.py.

## Fórmula (vem da análise da conta)
- Funciona: educativo (mitos, fatos, comparações com números), humor/identificação, resultado real. NÃO fazer post de oferta/preço/promoção (pior alcance).
- 0–3 s: gancho forte (pílula "PARE AGORA"/"VOCÊ SABIA" + título grande). 67–93% pulavam nos 3 s iniciais.
- Fim: CTA de comentário ("Comenta CONSÓRCIO/LANCE/EU/o número") — a conta tinha zero comentários.
- Sempre o aviso: contemplação por sorteio ou lance, conforme as regras do grupo. Números = "exemplo ilustrativo".
- NÃO usar a frase "Há (cobrança de) taxa de administração" em nenhum post, vídeo, legenda ou descrição (decisão do Vagner em 04/12). Falar da taxa só quando o conteúdo for sobre ela (ex.: desconto na taxa, "pergunte a taxa total").
- Não colocar o logo Magalu como arte gráfica nos vídeos/slides (a identidade é MELO). Fotos reais do Vagner com crachá/cordão Magalu ou dentro da loja Magazine Luiza estão LIBERADAS (aprovado pelo Vagner em 02/12). Não prometer contemplação garantida.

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
- Spec JSON com "slides" [{html, center?}] usando as classes de carrossel.html (kicker, h1, h2, p, g, r, hl, big, card, list/item, cta, small). 6–8 slides: capa com gancho, 1 ideia por slide, último slide com CTA + aviso de sorteio/lance (sem a frase da taxa de administração).
- `python3 render_carrossel.py spec.json pasta prefixo` gera JPEGs 1080x1350 (4:5). Salve em carrosseis/AAAAMMDD_tema_NN.jpg e o spec em studio/specs/.
- Acrescente em fila_carrossel.json: {data, tema, imagens:[caminhos relativos], legenda (gancho + CTA + mesmo rodapé)}.

## Narração com a voz do Vagner (ElevenLabs)
- Todos os Reels levam narração com a voz clonada "Vagner MELO": `python3 studio/narrar.py video.mp4 "texto" video_final.mp4` (precisa de acesso a api.elevenlabs.io). A chave fica no repositório PRIVADO vagnerp277-spec/melo-config, arquivo elevenlabs.txt: anexe com add_repo (access read), clone e rode `export ELEVENLABS_API_KEY=$(tr -d ' \n\r' < CAMINHO/melo-config/elevenlabs.txt)`. NUNCA imprima, copie para este repositório público, ou mostre a chave.
- O texto da narração acompanha o que aparece na tela, em linguagem falada e natural, 1ª pessoa ("Aqui é o Vagner…" só no fim, nunca no começo — o começo é o gancho). Ritmo ~2,3 palavras por segundo: para 23 s, ~50 palavras. Melhor ainda: gere a narração ANTES de renderizar, meça a duração e ajuste as durações das cenas do spec para cada trecho falado cair na cena certa (o vídeo não deve ficar parado no final).
- Termine com o CTA falado ("Comenta CONSÓRCIO que eu te mando uma simulação grátis"). Os avisos legais ficam na tela, não precisam ser falados.
- TODO vídeo precisa ter a voz do Vagner (decisão dele em 15/12/2026: vídeo sem voz não serve). Se a API falhar, tente de novo 3 vezes com alguns minutos de intervalo. Se continuar falhando, avise o Vagner LOGO NO INÍCIO do resumo, com o erro, que os vídeos ficaram sem voz e precisam ser refeitos assim que a chave voltar.
  - Plano B (13/12): 2D = render.py + music.py (spec guarda o texto em "narracao"); 3D e "Faz a conta" = `python3 studio/sem_voz.py 3d|fazconta ...` gera tempos estimados + áudio mudo e os scripts rodam normalmente (legenda na tela). Quando a chave voltar, apague os arquivos de voz e rode de novo para ter a voz do Vagner.

## Voz natural (atualizado 04/12 – aprovado pelo Vagner)
- Modelo eleven_v3, stability 0.5, similarity 0.85 (já nos scripts). Soa bem mais natural que o v2.
- Na série "Faz a conta comigo", cada fala do roteiro começa com uma tag de emoção em inglês: [casual], [thoughtful], [surprised], [sighs], [warmly], [excited]. Nos Reels 2D e 3D NÃO use tags (a legenda karaokê mostraria a tag).
- Roteiro coloquial, como se falasse no balcão: "Ó, se você...", "já parou pra pensar", "E olha que eu nem contei..., hein", reticências para pausas, números por extenso.
- Escrever o texto como fala de conversa: "Primeiro, ... Segundo, ..." em vez de "Um: ... Dois: ...".
- Evitar frases curtas demais e muitos pontos finais; usar vírgulas e expressões como "olha só", "presta atenção", "e aí".

## Reels 3D (2 por semana: quarta e sábado)
- Dos 7 Reels da semana, os que caem na QUARTA e no SÁBADO são em 3D (pasta studio/3d). Os outros 5 seguem o motor 2D com narração.
- Formato que funciona: lista numerada ("7 jeitos de usar a carta de imóvel", "5 coisas que dá pra comprar com consórcio", "3 tipos de lance"), 1 objeto 3D por item, em cima do pedestal dourado, com legenda karaokê. Exemplo pronto: studio/specs/3d_carta_imovel_7_jeitos.json.
- Spec: {"segs":[{"obj", "html", "fala", "cta"?, "disc"?}]}.
  - 1ª cena = gancho (obj "carta" ou "carta_carro"; html com <div class='kick'>…</div><div class='h'>…<b>destaque</b></div>).
  - Itens: html "<div class='num'>N</div><div class='h'>Título<br><b>destaque</b></div>" (no máx. 2 linhas curtas de título).
  - Última cena: pergunta + "cta" (ex.: "Comenta o número") + "disc" com o aviso legal (sorteio/lance, regras do grupo/análise de crédito; sem a frase da taxa de administração).
  - "fala" é o trecho narrado daquela cena (falado e natural: "Primeiro, …", "E sétimo, …"). A cena troca quando a fala dela começa. Total ideal 25–40 s.
- Objetos prontos em studio/3d/props.js (PROPS): carta, carta_carro, casa, predio, casa_predio, na_planta, terreno, construir, reforma, quitar, chacara, carro, moto, caminhao, cofrinho, aviao, calendario, moedas, dinheiro, sorteio, ok, nao, trofeu. Para um tema novo, crie um objeto novo em props.js com os helpers (box, mesh, materiais GOLD/CREAM/GREEN…), mantendo o estilo (formas arredondadas, cores da marca, cabe no pedestal).
- Prévia (sem gastar tempo de render): `cd studio/3d && python3 produzir_3d.py ../specs/SPEC.json /tmp/x.mp4 --frames 2,10,20,30` → olhe os JPGs (título, legenda e objeto sem se sobrepor; aviso legal legível no fim). A voz é gerada nessa 1ª chamada e reaproveitada depois (arquivos /tmp/x_voz.mp3 e /tmp/x_words.json).
- Vídeo final: `python3 produzir_3d.py ../specs/SPEC.json /tmp/x.mp4 SEED` (≈5 min para 35 s) e depois copie para a raiz como video_AAAAMMDD_tema.mp4. Precisa de google-chrome + playwright (WebGL por software, já configurado no script).

## Fotos do Vagner (studio/fotos)
- vagner_mesa_sorrindo, vagner_parede_madeira, vagner_notebook_loja, vagner_notebook_close, vagner_mesa_serio (1080 px de largura).
- Carrossel: um slide com {"photo":"fotos/ARQUIVO.jpg","pos":"center 12%","html":...} vira slide de foto (fundo da foto, degradê verde embaixo, logo clara). Use na capa e no último slide (CTA) — rosto real aumenta confiança. Exemplo: specs/carrossel_13salario.json.
- Mantenha o texto na parte de baixo (degradê verde). Crachá e loja Magalu podem aparecer.
- Colaboradores: NUNCA adicionar por conta própria. Só quando o Vagner aprovar para aquele post específico (ele decide antes de cada postagem). Formato em fila_carrossel.json: "colaboradores": ["usuario"] (até 3, sem @). Na produção semanal, pergunte no resumo se ele quer convidar alguém.

## Estratégia (doc de 02/12: https://claude.ai/artifact/EN5wgDPu85gEsrf5x2HbX8)
- Meta principal: conversas no WhatsApp vindas do Instagram (não curtidas). Todo post termina com UMA palavra para comentar (CASA, MOTO, LANCE, TROCA, 13, QUERO, META, FESTA, AGRO, número…).
- 5 pilares por semana (9 posts): Educação 3, Desejo 2 (inclui os 2 Reels 3D), Autoridade 2, Comercial 1, Conexão 1.
- Seu rosto em ≥ 2 posts/semana: capas de carrossel com studio/fotos e os "Vagner grava" (mandar roteiro de 30 s no resumo de domingo).
- Segmentos: casal que paga aluguel; 1º carro/moto para trabalhar; troca de carro; produtor rural/caminhoneiro; família com evento/viagem; investidor local. Não usar a mesma mensagem para todos.
- Gancho no 1º segundo com número ou erro comum; Reels de 20–35 s; legenda animada.
- Série recorrente "O que o vendedor não te conta" (transparência). Nunca prometer prazo, contemplação, aprovação de crédito, "melhor taxa" sem prova, nem "últimas vagas" falso.
- Nada de trechos de vídeo de terceiros/famosos.
- COMERCIAL (valores reais): só com a tabela vigente enviada pelo Vagner (studio/tabela_cartas.md, se existir). NUNCA colocar comercial direto na fila: produzir, mandar ao Vagner e só acrescentar à fila depois do "pode postar" dele. Sem tabela: trocar por um post educativo e avisar no resumo.
- Calendário do mês em studio/calendario_AAAA-MM.md (dezembro já pronto).

## Como o Vagner se apresenta (02/12)
- Usar sempre "Especialista em Consórcio Magalu" (nunca "representante") em slides, legendas, roteiros e respostas. Ex.: "Aqui é o Vagner, especialista em Consórcio Magalu em João Pinheiro".

## Duração dos Reels (Story automático)
Desde 03/12/2026 o Reels das 7h também sai no Story do Instagram (create_story), que aceita vídeo de 3 a 60 segundos.
Todo Reels novo deve ter **no máximo 55 segundos**. O Vagner reposta no Status do WhatsApp manualmente.

## Área de atendimento (03/12)
Sempre "João Pinheiro e região" (ou "João Pinheiro/MG e região") em legendas, rodapés, artes e textos. Nunca só "João Pinheiro".

## Série "Faz a conta comigo" (personagem 3D do Vagner) – aprovada em 04/12
- 1 Reel por semana, sempre no DOMINGO, no lugar de um Reel 2D. Personagem 3D (gerado no Gemini a partir das fotos do Vagner), poses em studio/personagem/: aponta, sorri, surpreso, surpreso2, pensa, joinha, bracos, tchau (PNG sem fundo, mesma escala: use height = altura_do_png × 0.92 px).
- Formato: uma conta de dinheiro do dia a dia em 5–6 cenas (gancho com valor → a conta → o número grande que choca → a virada → consórcio como planejamento → "Comenta PALAVRA"). 30–40 s. Números sempre "exemplo ilustrativo", sem preço de carta nem promessa de contemplação; rodapé: "Exemplo ilustrativo. Contemplação por sorteio ou lance, conforme regras do grupo."
- Ideias: aluguel x 10 anos (feito, 13/12); juros de um carro de R$ 60 mil financiado; R$ 500/mês por 5 anos guardados x consórcio; quanto custa esperar juntar à vista com a inflação; quanto da renda dá para pôr na parcela; moto financiada x consórcio.
- Produção: copie studio/fazconta/anim_aluguel.html para anim_TEMA.html e troque só o array SC (html de cada cena com classes .e e data-t = segundos depois do início da fala daquela cena; data-count/data-fmt para números que sobem) e a pose de cada cena. Roteiro = lista de falas (1 por cena) em fazconta/roteiro_TEMA.json, linguagem falada.
  1. `python3 fazconta/voz.py fazconta/roteiro_TEMA.json /tmp/fc` (precisa ELEVENLABS_API_KEY)
  2. Prévia: `python3 fazconta/render.py fazconta/anim_TEMA.html /tmp/fc /tmp/x.mp4 --frames 2,8,15,25` e olhe os JPGs
  3. Final: `python3 fazconta/render.py fazconta/anim_TEMA.html /tmp/fc ../video_AAAAMMDD_tema.mp4 SEED` (~5 min)

## Diretrizes de algoritmo, intenção e qualidade (definidas pelo Vagner em 05/12) – OBRIGATÓRIAS
### 1. Otimização pro algoritmo
Toda peça é desenhada para gerar, de forma natural: tempo de permanência, retenção, replays, salvamentos, compartilhamentos e comentários espontâneos.
- Retenção: gancho nos 2 primeiros segundos; abrir uma pergunta e só responder no fim (loop aberto); cortes a cada 2–3 s; nada de introdução.
- Replay: final que conversa com o início (loop) ou número/detalhe que passa rápido e dá vontade de rever.
- Salvamento: conteúdo útil para consultar depois (conta, checklist, lista, comparação) + "salva pra não esquecer" só quando fizer sentido.
- Compartilhamento: situação com que a pessoa se identifica ou que quer mostrar para alguém ("manda pra quem paga aluguel").
- Comentário espontâneo: pergunta de opinião/escolha fácil (1, 2 ou 3; "qual você acreditava?") além da palavra-chave do CTA.
### 2. Marketing de intenção
Antes de escrever, defina a INTENÇÃO da peça (ex.: fazer quem paga aluguel pedir simulação de imóvel). O início precisa: despertar curiosidade imediata, comunicar um benefício específico (com número ou resultado concreto) e dar motivo para continuar. Nada de conteúdo que só informa: provoque desejo, identificação ou curiosidade.
### 3. QMN (checar ANTES de entregar; se alguma resposta for "não", reestruture tudo)
1. Um desconhecido que nunca ouviu falar de consórcio entenderia?
2. Existe uma promessa clara no início?
3. O benefício é específico (número, prazo, situação real)?
4. Existe motivo para salvar ou compartilhar?
5. É melhor que a média do nicho (não é mais um "consórcio não tem juros" genérico)?
### 4. Entrega
Em todo resumo de conteúdo enviado ao Vagner, inclua para cada peça: a intenção, o resultado do QMN e os sinais otimizados (quais e por que aumentam a distribuição).
### 5. Regra Zero – análise dos últimos 30 posts (refazer toda semana com dados reais do Windsor; nunca inventar métricas)
Base de 05/12/2026 (30 posts, fev–dez/2026). Só 1 post teve salvamentos (13º: 4) → amostra pequena para "salvos".
REPETIR:
1. Carrossel numerado ligado a um momento de dinheiro ("3 jeitos de usar o 13º" = 1.016 views, 28 compartilhamentos, 4 salvos; "5 fatos sobre consórcio" = 898 views, 4 compart.).
2. Data/assunto do momento com dinheiro na mão (13º, Natal: 313 views, 2 compart.).
3. Prova real: cliente recebendo o bem (entrega da moto = 809 views, 3 compart.).
4. Comparação com números concretos (financiamento x consórcio: 427 views; R$ 50 mil: 279).
5. Pergunta de escolha fácil (1, 2 ou 3) e humor/identificação (meme da casa = 655 views) — únicos que geraram comentário/alcance acima da média.
PARAR:
1. Arte de oferta/preço (Dia dos Pais 52–56 views, Black Friday 31, Black das Blacks 31; 0 salvos, 0 compart.).
2. Frase motivacional genérica sem promessa ("Não deixe seus planos para depois" 112, "Você pode TUDO" 61, "qual porta você escolheria" 56).
3. Lista de produtos/assembleia e urgência com jargão ("Super assembleia", "contemplação imediata": 54–72 views).
### 6. Distribuição para desconhecidos
Quem vê nunca ouviu falar do perfil: conexão em poucos segundos, linguagem simples, ritmo rápido, exemplo concreto (valor, situação de João Pinheiro e região).
PROIBIDO: conteúdo genérico; trend sem estratégia; depender dos seguidores atuais; jargão que afasta iniciante (assembleia, carta, lance embutido sem explicar); CTA artificial só para gerar comentário. Cada elemento precisa de um objetivo.
### 7. Formato de entrega de cada peça
Intenção estratégica → Gancho → Estrutura completa → Otimização pro algoritmo → Marketing de intenção → Validação QMN → Sugestões para aumentar o alcance.

## Tema confirmado pelo Vagner (05/12): substituição de garantia no Consórcio Magalu
O Consórcio Magalu PERMITE substituir o bem dado em garantia, no mesmo padrão do Reel de referência (@dsc.investimentos.oficial, 278 curtidas / 283 compartilhamentos): a alienação passa do carro atual para o novo; o carro atual entra na loja como parte do pagamento e a carta de crédito cobre a diferença; não precisa quitar o consórcio para trocar. Sempre dizer "sujeito à aprovação da administradora, parcelas em dia e análise do novo bem". Reel 3D de 16/12: intenção = fazer quem tem carro alienado pelo consórcio (ou quer trocar todo ano) pedir simulação; gancho "Você pode trocar de carro SEM quitar o consórcio"; visual 3D escuro e limpo com destaques (carro velho → loja → carro novo, cadeado da alienação mudando de carro); legenda falada na tela; CTA "Comenta TROCA" + "manda pra quem gosta de trocar de carro". Roteiro próprio — não copiar texto do perfil de referência.


## Reels de teste (decisão do Vagner em 15/12/2026)
A partir de 16/12 os Reels diários saem como **Reel de teste** (trial_params graduation_strategy SS_PERFORMANCE): o Instagram mostra primeiro só para não seguidores e, se o vídeo for bem, compartilha com os seguidores. O Story continua saindo normalmente. Motivo: na semana 09-15/12 os Reels 2D ficaram com 8-17 de alcance (só seguidores).
