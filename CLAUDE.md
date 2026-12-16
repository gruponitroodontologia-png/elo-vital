# Memória de trabalho — Grupo Nitro / SAVO

> Este arquivo é a **memória viva** da nossa colaboração. O Claude Code o lê
> automaticamente no início de cada sessão — então toda conversa nova já
> começa sabendo de tudo o que combinamos. **Mantê-lo atualizado é rotina:**
> ao fim de um bloco de trabalho relevante, atualizo e faço commit. A Carla
> pode pedir "salva o aprendizado" a qualquer momento.
>
> Nunca gravar segredos aqui (senhas, service_role, tokens). Isto é um
> arquivo versionado e público do repositório.

## Quem é quem
- **Carla Gamba** — CD, Mestre; cofundadora e coordenadora de cursos do Grupo
  Nitro. É a interlocutora principal e a **autoridade clínica**: conteúdo de
  saúde só vai ao ar com validação dela. Fala-se com ela em **português**.
- **Grupo Nitro** — formação em segurança e sedação em odontologia.

## Como trabalhamos (regras combinadas)
- **Idioma:** sempre português (pt-BR).
- **Branch de trabalho:** `claude/focused-planck-5yplma`. A página em produção
  sai da `main` (merge → Vercel). **Nunca publicar/colocar no ar sem
  autorização explícita da Carla.**
- A cada alteração: **commit + push** e, quando for a página de vendas,
  **republicar o Artifact** (mesmo link, ver abaixo) e **regenerar
  `savo-elementor.html`** a partir do `index.html`.
- Preferir **decisões de ofício** a ficar pedindo escolha a cada frase — a
  linguagem já está acordada (ver abaixo). A Carla valoriza ação e ousadia.
- Entregáveis (PDFs, imagens) são gerados com Chromium/Playwright
  (`/opt/pw-browsers/chromium-*/chrome-linux/chrome`, `--no-sandbox`).

## Produto principal: página de vendas do SAVO
- **SAVO** = Suporte Avançado de Vida para a Odontologia. Curso híbrido de
  **32h** (16h telepresenciais ao vivo + 16h presenciais), **Turma 1 no Rio
  de Janeiro**.
- Arquivo: **`index.html`** (servido na raiz pela Vercel). Versão Elementor:
  `savo-elementor.html` (fatia fonts+style+body, regenerada a cada mudança).
- **Domínio em produção:** https://savo.gruponitro.com.br (Vercel, deploy
  automático a partir da `main`).
- **Artifact (prévia compartilhável):**
  https://claude.ai/artifact/HjrWsq7giVDM7NxdQqUfBb
- **Datas Turma 1:** telepresencial ao vivo **28/11, 30/11, 01/12, 02/12**;
  presencial **5 e 6/12** (9h–19h), Rio de Janeiro.
- **Programa (ordem atual):** 01 Monitorização (Profª Sandra Chicharo) ·
  02 Fundamentação Jurídica (Carla Gamba e Danielle Coelho) · 03 Avaliação
  Clínica e Populações Especiais (Carla e Danielle) · 04 Farmacologia e
  Resposta à Emergência (Carla Gamba) · Etapa Presencial.
- **Preço:** 1º lote R$ 2.970 à vista · **12× R$ 307** · lotes R$ 2.970 /
  3.170 / 3.370, mudam a cada 20 dias.
- **Checkout (Kiwify):** https://pay.kiwify.com.br/sttjYOY
- **WhatsApp:** (21) 93500-3307 (botão flutuante "Fale conosco" + FAQ).
- **Prazo da CFO** usado no lançamento: **janeiro de 2027** (habilitação em
  sedação).
- Decisão clínica: **cricotireoidotomia / via aérea cirúrgica REMOVIDA** de
  toda a página (fora do escopo do CD). Via aérea termina em **dispositivos
  supraglóticos** (resgate ventilatório).
- **Open Graph:** `assets/og-savo.jpg` (1200×630), URL absoluta no domínio.

## Formulário de captura de leads → Supabase
- Seção após o FAQ: "Ficou interessado? Deixe seu contato." Campos: **Nome e
  WhatsApp obrigatórios, e-mail opcional**. Fallback para WhatsApp se a rede
  falhar.
- **Projeto Supabase:** ref `uwtdwzlewzbktlkluqmw`
  (https://uwtdwzlewzbktlkluqmw.supabase.co). Tabela **`leads`**
  (nome, telefone, email, origem='site-savo', criado_em). RLS **insert-only**
  para a chave pública (o site só grava; ninguém lê a base por ela — proposital).
- A **chave publishable** fica no `index.html` (é pública por design).
- Para **ler os leads**: usar o **conector MCP do Supabase** (quando
  disponível na sessão) ou o painel. Nunca commitar a `service_role`.
- Limitação conhecida: a **rede do ambiente bloqueia o domínio do Supabase**
  por `curl`/CLI, a menos que seja liberado em Network access do ambiente.

## Linguagem da marca (acordada — aplicar sempre)
- **Registro técnico-científico**, elevado, com **ritmo e sedução** (nada de
  frases chãs/amadoras). Público: cirurgiões-dentistas diferenciados.
- **Sempre ancorar afirmações clínicas em literatura real** (PubMed,
  conferida na fonte; nada de "(a verificar)"). Citar autor/ano; em vídeo
  falado a Carla gosta de dizer "a literatura diz: … — e cita os autores".
- **Proibido o verbo "virar"** ("virar reflexo" etc.). Usar **transformar,
  consolidar, elevar, automatizar** (automaticidade).
- **A norma entra como confirmação, nunca como ameaça.** Não usar "cobrar".
  Preferir "a CFO 295/2026 estabelece…".
- Termo da casa: **"sedação em odontologia"** (nunca "sedação odontológica").
- Sem promessa de faturamento; escassez só real (turma até 20, prazo CFO);
  títulos exatos; sedação profunda **não** como prática autorizada (suspensão
  judicial).
- Frase-âncora da norma: *"O cirurgião-dentista deverá estar apto a prevenir,
  reconhecer, manejar e resgatar."* (CFO 295/2026, art. 11, §1º).

## Guia Interno Nitro de Vendas e Sedução (base estratégica)
Doc (Claude Docs): "Guia Interno Nitro de Vendas e Sedução"
(artifact id `dda8d46e-6529-4cf0-bd4e-f621e375d841`). Essência:
- **Jornada de sedução (5 etapas):** Reconhecer o risco → Incomodar (oceano
  vermelho) → Revelar o caminho → Destravar objeções → Decidir. A oferta só
  depois que o colega sente o problema.
- **Princípios-chave:** 1) risco antes do desejo; 3) o colega chega à
  conclusão por si (perguntar antes de afirmar); 4) fisiologia antes da norma;
  5) norma como confirmação; 6) todo risco vem com o caminho; 10) só prometer
  o que se entrega.
- **Trilha Nitro:** Mapa de Decisão (grátis) → PSP → SBV → **SAVO** → Sedação.
- **Equipe = "Mente Mastermind":** multiprofissional (dentistas, enfermeiros,
  advogados) com vivência em sedação, emergências e terapia intensiva —
  *"quem ensina é quem pratica o resgate"*.
- **CTA de topo** padrão é o Mapa de Decisão (grátis); SAVO é degrau de decisão.

## Referências científicas já conferidas (banco de evidências)
- **McCaw et al., Adv Simul, 2023** — sem treino, o tempo até a ventilação de
  resgate sobe de ~57 para ~90 s em 4 meses. DOI 10.1186/s41077-023-00244-5
- **Weinger et al., 2026 (preprint)** — desempenho em crise associado à
  exposição prévia ao cenário crítico. DOI 10.64898/2026.09.10.26362280
- **Chan et al., PLOS Glob Public Health, 2023** — decaimento de habilidade em
  6 meses. DOI 10.1371/journal.pgph.0000705
- Vias aéreas/supraglóticos e laringoespasmo: dossiê já entregue (Rosenberg/
  Becker Anesth Prog 2014; NAEMSP 2022; de Carvalho CC Anesth Analg 2025;
  Weba 2025; Rasheed 2024; etc.).

## Lançamento (playbook)
- **Hoje (avant-première):** vídeo talking-head da Carla (teleprompter) para a
  **comunidade**, com o link de compra. Exclusivo, "vocês primeiro".
- **Amanhã:** **aula gratuita de vias aéreas** (YouTube) e, depois dela,
  **lançamento público** com Reels (talking-head) + carrossel + enquete nos
  Stories (pergunta: "paciente dessaturando — avalia primeiro: ventilação,
  perfusão ou oxigenação?").
- Gancho do lançamento: **"60 segundos"** (cena de emergência) + prazo da CFO.
- Formatos gravados pela Carla são **talking-head** (sem encaixar outras
  imagens); citações entram como **legenda**, não precisam ser faladas.

## Plano Odisseia e frentes ligadas
- **Pasta `odisseia/`** (desde 03/11/2026) é a **versão oficial** do plano e
  das frentes; `odisseia/README.md` tem o índice e o passo a passo. Toda
  decisão nova entra nos arquivos da pasta, com data. O Claude Docs fica para
  o que a equipe edita junto (tabela dos podcasts).
- **Plano Odisseia 2026–2031** (`odisseia/plano-odisseia-2026-2031.md`;
  original no Claude Docs, artifact
  `541226f7-17b2-40cf-8c49-10b8604495e2`): meta R$ 100 mil/mês em out/2031;
  8 h semanais protegidas; Teste do ikigai (3 perguntas) para toda ideia nova;
  no máximo 3 prioridades por trimestre; revisão trimestral na S10 (14–18/12).
- **Frente Podcasts** (Claude Docs, artifact
  `ba3b74e7-23af-4d57-9ad3-81023cc467ff`): mensagens pelo direct em nome da
  página, pauta quente CFO 295 + RDC 1002, tabela de acompanhamento.
  Cortes de maior alcance: Sondar 184 mil (história da odontologia) e 26 mil
  (anestesia médica × sedação). Odontologia sem Medo descartado (sem entrevistas).
  **Fio de todas as conversas (16/12): "resoluções que trazem soluções"** —
  RDC 1002 (ambiente) + CFO 295 (profissional) sempre juntas, origem do
  Projeto Cultura de Segurança; analogia do cinto de segurança e da Lei Seca
  (norma estranhada, depois hábito porque protege); cada episódio com um caso
  clínico ancorado em artigo (ex.: anafilaxia, Stories 10X).
- **Live gratuita Habilitação (21/12): CANCELADA** — nenhum inscrito
  (decisão de 16/12). Dúvidas seguem no individual / episódio do podcast.
  Podcast da casa: **Gruponitroodonto** (desde ago/2021); episódio-convite
  open.spotify.com/episode/5bnqozUqWBaZbUrk6BsWCt (o "Comece por aqui" está
  desatualizado, não usar). Guia de Preenchimento (7 passos) fixado na
  comunidade (300+ pessoas). PodSondar: proposta de episódio curto gravado
  por eles no CIOSP, **28 a 30/01/2027** (pauta "O consultório", RDC 1002).
  Programação (16/12): **feito em 16/12** — mensagem pessoal da Carla ao
  Entre Nós (direct) e ao PodSondar (pessoal, sem pedir gravação; texto
  final no doc); media kit até 06/01; **07/01 (lua nova)** envios ao Voz da
  Inclusão, Autismo sem Culpa e Entre Nós (05/01 a Carla atende no Rio);
  14/01 retomada. Lembretes na Google Agenda. **12 e 13/01: Carla em
  Brasília (Comissão do CFO), quase sem atividade: não agendar nada com ela.**
  **Gravações de podcast só a partir de 15/02/2027** (31/01–14/02 fechado:
  pós-CIOSP e Carnaval); no máximo duas por mês.
  Mensagens de fim de ano (envio ter 22/12) ficam no Claude Docs "Mastermind
  2027 — agenda e início", seção "Fim de ano 2026".
- **SOBRASO:** a Carla **integra a diretoria até abril/2027** e é **presidente
  eleita para o biênio 2027–2028**. Usar "presidente eleita"; não "preside".
- **Mastermind 2027** (atualizado em 12/12/2026; vale o Claude Docs
  "Mastermind 2027 — agenda e início", https://claude.ai/artifact/MPTkE31jyVwhWFku2eyBXp,
  ligado ao "Plano Odisseia — Ano 1 unificado",
  https://claude.ai/artifact/3jtXzsaKEUKo9jF98u3vm4): **7 conselheiros**
  (confirmado em 12/12: Gamba Jr = irmão, design; Rodolfo Paiva = engenharia
  de produção; Luciana Seves = educadora, comunicação em saúde; Lúcia Sperb =
  SUS; Maria Cristina Rezende; Fernanda Duran = TI, mora em Portugal, olhar de inovação e oportunidade (tratar com sutileza); Fabiola Serra = Piauí, empresária próspera da odontologia com sedação). Uma Cadeira do
  Conselheiro garantida para cada um (fev–ago); set–nov em rodízio. Terceira quarta do mês, 20h–21h, online; **1º encontro qua
  20/01/2027** (série na Google Agenda, jan–nov, Meet meet.google.com/gch-rdci-tud). Convite pelo Google Forms "Mastermind" (8 seções), enviado
  12/12, respostas até 15/12. Presente: *O desaparecimento dos rituais*
  (Byung-Chul Han). `odisseia/mastermind.md` guarda o histórico (desenho
  antigo de 7 pessoas e reunião de 14/12, superados). A Carla prefere
  Google Docs/Claude Docs a .md para ler e copiar.
- **Permanecer no Cuidado** (método de longevidade clínica da mulher
  cirurgiã-dentista 50+; pasta no Drive). Revisão e proposta de integração ao
  Odisseia em `odisseia/permanecer-no-cuidado/` (revisão, manifesto e keynote revisados). A tabela de referências do
  dossiê original tem números errados: usar só a versão conferida.

## Pendências / próximos passos
- **Resolução CFO-SEC-310, de 14/12/2026** (ad referendum do Plenário; lida na
  fonte pela conversa "Stories 10x"): **prazo do requerimento por experiência
  prorrogado até 05/07/2027** (arts. 40 e 59 da 295); e, **pela via da
  experiência, a Avançada não depende da Básica prévia**. Pela via de
  formação, a Básica continua pré-requisito. Citar sempre com a fonte e a
  nota ad referendum. Link oficial:
  https://sistemas.cfo.org.br/visualizar/atos/RESOLU%C3%87%C3%83O/SEC/2026/310/
  A página do SAVO não cita o prazo da CFO (conferido em 15/12). O Guia do
  requerimento (PDF de 11/12) ainda cita 27/01/2027: lista de alterações
  está na conversa "Stories 10x".
- Prazo original (substituído): 27/01/2027, 180 dias da publicação da 295 no
  DOU (31/07/2026). A tutela de 06/08/2026 suspende só a sedação profunda.
- Alinhar **títulos do corpo docente** da página com o Guia (ex.: Profª Dra.
  Carla Gamba + Board/Loyola; Luiz Alberto — Mestre em Saúde Coletiva; etc.).
- Checar discrepância do checkout: página anuncia 12× R$ 307; Kiwify calculava
  R$ 307,17 (17 centavos).
- (Opcional) Liberar Supabase na rede do ambiente + guardar `SUPABASE_SERVICE_KEY`
  como secret para consultas via CLI.
