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
  Nitro; **membro fundadora da SOBRASO** (sociedade afiliada à IFDAS — International
  Federation of Dental Anesthesiology Societies). É a interlocutora principal e a **autoridade clínica**: conteúdo de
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
- **Drive: só o que vai ser usado** (Carla, 30/11/2026). Decisões e revisões se resolvem na conversa; na pasta da aula fica apenas a versão atual de cada peça (ROTEIRO, SLIDES pptx/pdf, vídeos, dossiê), com "(atual)" no nome. Versões antigas vão para a subpasta "Versões anteriores". Respostas objetivas.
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
  **Atenção (Carla, 16/11/2026): as datas vão mudar.** Não citar datas da turma em peças de divulgação até a confirmação das novas.
- **Programa (ordem atual):** 01 Monitorização (Profª Sandra Chicharo) ·
  02 Fundamentação Jurídica (Carla Gamba e Danielle Coelho) · 03 Avaliação
  Clínica e Populações Especiais (Carla e Danielle) · 04 Farmacologia e
  Resposta à Emergência (Carla Gamba) · Etapa Presencial.
- **Preço:** 1º lote R$ 2.970 à vista · **12× R$ 307** · lotes R$ 2.970 /
  3.170 / 3.370, mudam a cada 20 dias.
- **Oferta SBV + SAVO:** o CD que adquirir os dois tem **40% de desconto no SBV até 23h59 de
  16/11/2026**. Sem oferta para equipe neste momento. A prática do SBV acontece junto com a
  etapa presencial do SAVO (5 e 6/12, Rio). Texto de venda no doc da campanha da #11, seção 2b.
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
- **Proibido "é da …"** como posse ("não é da sedação", "é da Odontologia"): usar "competência de", "domínio exclusivo de". "Pertencer" é aceitável.
- **Proibido o verbo "virar"** ("virar reflexo" etc.). Usar **transformar,
  consolidar, elevar, automatizar** (automaticidade).
- **A norma entra como confirmação, nunca como ameaça.** Não usar "cobrar".
  Preferir "a CFO 295/2026 estabelece…".
- **Títulos, assuntos de e-mail, títulos de reels e chamadas também em registro
  científico** (pedido da Carla, 09/11/2026): nada de ganchos coloquiais ou de
  efeito ("qual peça caiu?", "até amanhã", "o silêncio não é alívio"). Padrão:
  enunciado técnico, substantivo, com o conceito clínico explícito (ex.: "Via
  aérea, monitorização e suporte de vida: competências de toda a Odontologia").
- **Padrão de definição técnico-científica** (exemplo da Carla, 16/11/2026, slide 3 da #12): *Ventilação: processo mecânico de renovação do gás alveolar, determinado pelo fluxo aéreo entre a atmosfera e os alvéolos. Oxigenação: processo de transferência de O₂ dos alvéolos para o sangue capilar pulmonar, por difusão através da membrana alvéolo-capilar. Perfusão: fluxo sanguíneo através da microcirculação tecidual, responsável pelo aporte de O₂ e substratos metabólicos às células.* Definir pelo mecanismo, com o substrato anatômico e a função.
- **Evitar construções negativas pobres** do tipo "o primeiro não é um aparelho", "não é X, é Y" (Carla, 16/11/2026). Afirmar pela positiva e pela sequência: "o primeiro recurso é humano: o pessoal responsável; na sequência, os equipamentos".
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
- **Via aérea pediátrica (Aula #12, esquemas em `aulas-vias-aereas/esquemas-crianca/`):** Harless 2014 (occipício, língua, epiglote em "U", cricoide C4→C6, O₂ 6 × 3 mL/kg/min, Poiseuille) doi:10.4103/2229-5151.128015 · Holzki 2018 (cricoide funcionalmente mais estreito) doi:10.1111/pan.13281 · Tobias 2015 (imagem: glote) doi:10.1111/pan.12528 · Patel 1994 (SpO₂ 90%: 96 s lactente × 382 s adolescente) doi:10.1007/BF03011582 · Kitamura, Lancet 2010 (71% de PCR extra-hospitalar pediátrica não cardíaca; o "80% respiratório" NÃO foi encontrado na literatura conferida) doi:10.1016/S0140-6736(10)60064-5.
- **Fukayama e Yagiela, Int Dent J 2006** (doi:10.1111/j.1875-595x.2006.tb00081.x): texto integral lido e traduzido em 16/11/2026 (Claude Docs, uso interno, não distribuir: https://claude.ai/artifact/K7gaUm8b7pMBygvoQh84fL). Confirma a ordem dos monitores e as "tendências deletérias reversíveis"; o estetoscópio pré-traqueal é o único monitor que detecta rapidamente obstrução parcial e secreções; apneia detectada pela ausculta em média em 34 s (Cooper e Cullen 1990). "Oximetria é indicador tardio" NÃO está neste artigo: a fonte é o livro de Danielle Bastos e Samantha Ceccon, *Manual Avançado de Via Aérea: adulto e pediátrico* (informado pela Carla; editora e ano a confirmar).
- Vias aéreas/supraglóticos e laringoespasmo: dossiê já entregue (Rosenberg/
  Becker Anesth Prog 2014; NAEMSP 2022; de Carvalho CC Anesth Analg 2025;
  Weba 2025; Rasheed 2024; etc.).

## Odontologia do Sono: divulgação (informado pela Carla, 16/11/2026; norma do CFO a citar quando conferida)
- Não é especialidade reconhecida pelo CFO: proibido anunciar "Especialista em Odontologia do Sono" ou "Habilitado pelo CFO em Odontologia do Sono".
- Permitido: divulgar a atuação clínica (ronco e apneia com aparelhos intraorais) e títulos acadêmicos reais (pós-graduação lato sensu reconhecida pelo MEC, certificação ABROS/ABS), sem induzir a erro.
- Prova de certificação ABROS/ABS: exige curso de formação com carga horária mínima de 180 h específicas, em um único curso (informado pela Carla, 16/11/2026).
- Exame domiciliar = poligrafia respiratória domiciliar (HSAT, tipo III; Kapur 2017). **O CD pode solicitar polissonografia com finalidade odontológica** (bruxismo do sono, terapia com aparelho intraoral): ANS, Súmula Normativa nº 11/2007 (exames requisitados por CD com finalidade odontológica devem ser cobertos) e RN 465/2021, art. 1º (conferido por busca, 16/11/2026; texto integral da súmula e vigência a confirmar no site da ANS). O diagnóstico da AOS é médico; na prática, operadoras podem exigir pedido médico. Pedido no receituário do CD: identificação, CRO, exame especificado (ex.: polissonografia basal de noite inteira, com EMG de masseter e temporal se bruxismo), justificativa odontológica e CID.

## CFO 295/2026 — SBV e SAVO (conferido no texto da resolução, 09/11/2026)
- **Art. 15, § 2º** — *"Para todos os níveis de sedação, é necessário ter o protocolo
  operacional de emergência disponível no ambiente, assim como formação e atualização
  periódica do cirurgião-dentista em Suporte Avançado de Vida para a Odontologia ou
  equivalentes, e em Suporte Básico de Vida (SBV) para a equipe."*
- **Art. 34, VI, a** — conteúdo obrigatório do curso de Habilitação Básica: treinamento em
  SBV e SAVO ou equivalente, e manejo de vias aéreas com dispositivos supraglóticos.
- **Art. 39, II** (registro por experiência, Básica) e **Art. 55, II** (Avançada) —
  certificação atualizada, obtida nos últimos 2 anos, em SBV e SAVO ou equivalente.
- **Art. 48** — habilitado na Avançada: certificação em SBV e SAVO atualizada pelo menos a
  cada 2 anos. **Art. 49** — equipe da Avançada: SBV a cada 2 anos.
- Atenção: a obrigação vale para quem realiza sedação; não é exigência para todo CD.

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

## Projeto Cultura de Segurança (aulas semanais no YouTube)
- Aulas **semanais, quinta às 11h11**, numeradas "Aula #N". Pasta no Drive:
  "Youtube - Cultura de Segurança" (uma subpasta por aula). Duração-alvo ~20 min; a #12 foi admitida com ~25 min (Carla, 15/11/2026); a #11 ficou com 29 min (2.481 palavras; ritmo real ~85 palavras/min → teleprompter de até ~1.700 palavras).
- **Saudação das aulas gravadas: "Olá"** no início do olho no olho (nunca "bom dia": a aula é assistida a qualquer hora; Carla, 16/11/2026).
- Formato: abertura **olho no olho (~1–2 min, sem slide)** → roteiro com
  ~10–12 slides no visual da página, **sem preço**.
- Toda semana: **roteiro + newsletter (terça 18h + lembrete quinta 7h, disparo
  Fabrício) + 1 reel + 2 stories** (formato confirmado pela Carla em 09/11/2026);
  há **depoimentos** de alunos para usar nos stories e na newsletter. Referências na descrição do YouTube.
- Regras da #10: nenhum curso habilita, inclusive o nosso; urgência só real
  (vagas, prazos de condição), nunca o prazo do Conselho.
- **RDC 1002/2025 = ANVISA**, publicada em 15/12/2025 (PSP do consultório; prazo de adequação a confirmar com a Carla).
- Novembro: aulas sustentam a venda da **Trilha 295**.

## Trilha 295 (Programa de Complementação para a Habilitação Básica)
- Lançada em live em 05/11/2026 (replay no Substack:
  https://gruponitro.substack.com/p/replay-live-lancamento-programa-de).
- Público: CD habilitado em N2O que já usa, ou não, benzodiazepínicos e
  anti-histamínicos com finalidade sedativa. Reúne complementação de carga
  horária + certificações exigidas para a Habilitação Básica em Sedação.
- Percursos versáteis (raciocínio farmacológico, prática clínica supervisionada,
  suporte de vida, ou completo até o pedido de registro). **Trilha 295 Online:
  104 h telepresenciais.** Página: https://gruponitrosedacao.com.br/trilha295
- Black Friday: 47% de redução no custo total até 16/11.
- `gruponitro.substack.com` está liberado na rede do ambiente (Instagram não).

## Aulas gratuitas de vias aéreas (11, 12 e 13)
- Material em `aulas-vias-aereas/` (dossiês 01–02 com DOIs, tradução do reel
  da Sedation Academy, roteiro das 3 aulas, texto "Olho no olho" da Aula 11).
- Tese: "a via aérea não é domínio exclusivo da sedação: é competência de toda a Odontologia". (Regra de linguagem: **nunca "é da …"** — ex.: "não é da sedação", "é da Odontologia"; "pertencer" é aceitável, mas preferir "competência de", "domínio exclusivo de".)
- **Aula #11: quinta, 12/11/2026, 11h11** · #12 em 19/11 · #13 em 26/11.
- **Arco pedagógico (Carla, 16/11/2026):** #11 e #12 = **reconhecer o risco**; #13 = **prevenir, manejar e resgatar** (pré-oxigenação, posicionamento para o atendimento, posicionamento na emergência, supraglóticos).
  Perguntas: #11 abriu "o risco à via aérea existe em toda a Odontologia?" e fechou com a ponte para a #12;
  #12 = "Se o risco existe em nossa rotina clínica, como devemos avaliar o nosso paciente?" (anatomia: 5 particularidades; fisiologia: 5);
  #13 = "Reconhecido o risco, como prevenir a deterioração, manejar a via aérea e resgatar a ventilação?".
  O estetoscópio pré-traqueal pertence ao **reconhecimento** (#11–#12), não ao manejo. Ilustração de manejo/resgate: máscara com válvula e reservatório (ambu), reservada para a #13 (`slides-aula13/img/bvm.png`). Símbolo do reconhecimento na #12: estetoscópio pré-traqueal sobre a traqueia no perfil 3D (`img/pretraq.png`).
- **Links de revisão da #12 (abrem no Claude, inclusive no celular):** teleprompter editável (Claude Docs) https://claude.ai/artifact/TfoPP7zBFejjpzXNpCPLNt · slides com áudios https://claude.ai/artifact/7JrSPmtMhoNHzyxVLyrz43
- **Campanha da #12 (Claude Docs, 16/11/2026):** https://claude.ai/artifact/WLAjoemjH7BmwSwuiMZLTd · base = hierarquia de Fukayama e Yagiela (pessoal responsável → PA → oxímetro → ECG → estetoscópio pré-traqueal ou capnógrafo); newsletter terça 17/11 18h, lembrete quinta 7h, reel, 2 stories; sem oferta com prazo (Black Friday encerrada em 16/11).
- **YouTube da #12 (Carla, 16/11/2026):** título "Respirar não é sinônimo de oxigenar! O que todo dentista precisa reconhecer na avaliação da via aérea."; capa `aulas-vias-aereas/Capa YouTube - Aula 12.png`; descrição em `191126YOUTUBE - Aula 12 - Titulo e Descricao.txt`; a frase de abertura ("Um paciente pode apresentar movimentos respiratórios…") abre o olho no olho; reel e stories da campanha reescritos nesse eixo (ventilação · oxigenação · perfusão; Patel 1994). A Carla alterou a newsletter por conta própria.
- **Divulgação da #13 (Carla, 16/11/2026):** ponto central = estetoscópio pré-traqueal (Fukayama e Yagiela 2006: o monitor respiratório mais custo-efetivo e rápido; único que detecta rapidamente obstrução parcial e secreções) + limite da vigilância (Cooper e Cullen, J Clin Monit 1990, doi:10.1007/BF02842486: interrupção silenciosa do som percebida em média em 34 s; 2,3% > 4 min; o estudo interrompeu o som, não mediu apneias reais). Rascunho de newsletter, lembrete, reel e stories em `aulas-vias-aereas/15-aula13-divulgacao-ponto-central.md`.
- **Aula #13 · teleprompter versão 1 (30/11/2026):** `aulas-vias-aereas/17-aula13-TELEPROMPTER.md` (+ docx; Drive › Aula 13). 13 blocos, ~1.800 palavras (~21 min), 15 slides a montar. Evidências novas conferidas no PubMed: Ye BMJ 2025 (lateral × dorsal: hipoxemia 5,4% × 15,0%, n=2.143 adultos sedados) · Sago J Oral Maxillofac Surg 2021 (alto fluxo nasal em odontopediatria: elevação de mandíbula 10 × 3 de 15) · Joffe Anesthesiology 2010 (máscara com 2 mãos: ventilação inadequada 14% × 5%) · AHA/AAP 2025 (corpo estranho: criança 5 golpes + 5 compressões abdominais; lactente 5 + 5 torácicas) · Couper Resuscitation 2020 (remoção precoce por quem está presente: OR 6,0 de bom desfecho neurológico) · Kim J Dent Anesth Pain Med 2026, texto integral lido (DALS na Coreia: 65,6% de 181 dentistas viveram emergência; confiança 4,86/10; programa de 2015, simulação, 9 h, certificação de 2 anos). Data da gravação a confirmar.
- **Aula #13 · versão 2, 25 min (30/11/2026):** a #12 ficou com 45 min para 2.064 palavras (ritmo real ~46 palavras/min, com as explicações livres da Carla) → para 25 min, teleprompter de ~1.000–1.150 palavras. v2 em `17b-aula13-TELEPROMPTER-v2-25min.md` + docx; teleprompter editável (Claude Docs): https://claude.ai/artifact/9tFhELZ6uv8V6JqjyWMipR. Bloco do gasping incluído (Kitamura, Perkins 2006, Bobrow 2008). O texto "Quando a segurança deixa de ser uma escolha e se torna uma norma" saiu da #13 (proposta: aula própria sobre RDC 1002/2025 e PSP).
- **Aula #13 GRAVADA (Carla, 30/11/2026): 33 min no total.** Slides finais: 14 (corpo estranho suprimido, prática no SAVO); Drive › Aula 13 só com a versão atual. Reel derivado em `aulas-vias-aereas/19-reel-certificacao-e-conhecimento.md` (certificação × conhecimento; Lei Seca, fumantes, cinto; fecho no SAVO). Prioridade: **fechar a turma do SAVO** usando as 3 aulas como caminho.
- **Esquemático-marco da série (Carla, 16/11/2026):** corte sagital geométrico em `slides-aula12/3d/sagital.svg` (fonte editável) → 3D com `node render-sagital.js` (cena-sagital.html). Cores: supraglótica rosé, glote (prega vestibular rosa-claro, prega vocal branca), infraglótica vinho, epiglote dourada, ossos creme, cartilagens lilás. Versão com estetoscópio: `sagital-pretraq.svg`. Imagens: `img/perfil.png`, `img/pretraq.png`, `img/sagital-legendas.png` (18 estruturas numeradas). Próximo, se a Carla quiser: vista superior da laringe (base da língua, valécula, epiglote, pregas vestibulares e vocais).
- **Slides da #12:** `aulas-vias-aereas/slides-aula12/` (HTML-fonte, PDF, PPTX sem notas com áudios embutidos, HTML para navegador). Cenas 3D translúcidas em `slides-aula12/3d/cena.html` (three.js; `npm i three@0.169.0` na pasta; render com `node render.js`).
- Pacote completo da #11 (roteiro, newsletter, reels, stories) em
  `aulas-vias-aereas/05-aula11-pacote-da-semana.md`.
- SARI = Simplified Airway Risk Index (El-Ganzouri 1996).
- **Docs editáveis da #11 (Claude Docs):** teleprompter https://claude.ai/artifact/FRwXLA99vDpjVVGW2LZbjV ·
  campanha da semana (newsletter, e-mails, 5 reels, stories; vende **SAVO** para toda a Odontologia e
  **Trilha 295** para quem já tem a sedação na rotina) https://claude.ai/artifact/ChHhFHyL4GZ1EqRagrNmvU
- **Fio das peças de divulgação da série (#11–#13), pedido da Carla em 09/11:** partir do
  **estetoscópio pré-traqueal** (Boriosi 2019; Somri 2017), apresentar o que cada uma das 3
  aulas pretende, conectar à **alfabetização em cultura de segurança** (Magda Soares:
  alfabetização → letramento em camadas; a sedação é uma das camadas) e deixar claro que
  **há prazo e há razão** para a qualificação (Tokede 2024, Lo 2025). **Sobre prazos, basta citar
  que as resoluções (RDC 1002/2025 e CFO 295/2026) devem ser cumpridas — sem datas.** As regras
  não mudaram: norma como confirmação, nunca como ameaça.
- **Reel em tela dividida com o vídeo da Sedation Academy** (pedido de autorização em inglês + roteiro, sem dizer que o vídeo está "errado": o Projeto **amplia o olhar**): https://claude.ai/artifact/PXKnSGaXKguqNSmURqkF9V
  **Autorização da Sedation Academy recebida em 09/11/2026** (pelo Instagram); professor do vídeo: **Dr. Jason Brady**; eles pediram para ver a versão final antes da publicação. **Versão 2 aprovada por eles em 10/11/2026 e publicada pela Carla (reel + story do depoimento da Jéssica Aires com Trilha 295 Online)** (`aulas-vias-aereas/Reel Aula 11 - Sedation Academy e Carla Gamba (versao 2).mp4`).
- Apresentação final da #11: 15 slides (slide 2 = Apresentadora, padrão das aulas), sem marca d'água,
  PDF e PPTX sem notas (as notas aparecem no Zoom).

- **Acervo da aula de Via Aérea do SAVO:** `aulas-vias-aereas/14-ACERVO-SAVO-via-aerea.md` (tudo o que sai das aulas gratuitas e vai para o aprofundamento no SAVO; acrescentar a cada corte).

## Pendências / próximos passos
- **Áudios da Aula #12** em `aulas-vias-aereas/audios-aula12/` (ronco, estridor, sibilos, ronco seguido de silêncio; créditos em CREDITOS.txt, Wikimedia Commons CC BY-SA). Wikimedia liberado na rede (14/11/2026), mas limita downloads (erro 429): usar as versões "transcoded" do upload.wikimedia.org. **Gorgolejo pendente** (sem gravação clínica aberta).
- **SBV NÃO é pré-requisito do SAVO** (Carla, 09/11/2026): é um produto que pode ser
  oferecido. A página de vendas (`index.html`) ainda diz que é pré-requisito (seção de
  pré-requisitos, ficha da turma e 2 perguntas do FAQ) — corrigir quando a Carla autorizar.
- Confirmar a **data-limite exata + artigo** do prazo da CFO (hoje usamos
  "janeiro de 2027" como informado pela Carla).
- Alinhar **títulos do corpo docente** da página com o Guia (Carla: **"Profa. Carla Gamba" (MSc), nunca "Dra."**, confirmado em 08/11/2026; Luiz Alberto — Mestre em Saúde Coletiva; etc.).
- Checar discrepância do checkout: página anuncia 12× R$ 307; Kiwify calculava
  R$ 307,17 (17 centavos).
- (Opcional) Liberar Supabase na rede do ambiente + guardar `SUPABASE_SERVICE_KEY`
  como secret para consultas via CLI.
