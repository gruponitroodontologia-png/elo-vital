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
- **Datas Turma 1 (ADIADA — jan/2027):** não houve quórum para 5-6/12.
  Presencial **22 e 23 de janeiro de 2027** (9h–19h), Rio de Janeiro.
  Telepresencial (4 encontros ao vivo): **datas a definir** ("data em breve").
  Na página, cabeçalhos dos módulos: "Ao vivo · 4h · data em breve".
- **Programa (ordem atual):** 01 Monitorização (Profª Sandra Chicharo) ·
  02 Fundamentação Jurídica (Carla Gamba e Danielle Coelho) · 03 Avaliação
  Clínica e Populações Especiais (Carla e Danielle) · 04 Farmacologia e
  Resposta à Emergência (Carla Gamba) · Etapa Presencial.
- **Corpo docente (cards de stories, confirmados pela Carla em 05/12/2026):**
  Profa. Carla Gamba — Cirurgiã-dentista · **Mestre em Saúde Coletiva**
  (no SAVO: inclui estetoscópio pré-traqueal); Profa. Sandra Chicharo —
  Enfermeira · Mestre e doutora; Prof. Alex Duarte — Enfermeiro · Mestre em
  Enfermagem (EEAN/UFRJ); Profa. Danielle Coelho — Cirurgiã-dentista · Mestre
  em Periodontia. **Anatomia e fisiologia da via aérea: todos os professores.**
- **Preço:** 1º lote R$ 2.970 à vista · **12× R$ 307** · lotes R$ 2.970 /
  3.170 / 3.370, mudam a cada 20 dias.
- **Checkout (Kiwify):** https://pay.kiwify.com.br/sttjYOY
- **WhatsApp:** (21) 93500-3307 (botão flutuante "Fale conosco" + FAQ).
- **Prazo da CFO (atualizado 15/12/2026):** a **Resolução CFO-SEC-310, de
  14/12/2026** (*ad referendum* do Plenário, em vigor na publicação) prorrogou
  até **5 de julho de 2027** o requerimento de Habilitação Básica e Avançada
  **por experiência profissional** (arts. 40 e 59 da 295; o prazo original era
  **27/01/2027**, 180 dias da publicação no DOU de 31/07/2026). Art. 2º: pela
  via da experiência, a **Avançada independe de prévio registro na Básica**
  (arts. 43 e 44, II e III, não se aplicam). A página do SAVO não cita o prazo
  (conferido em 15/12); o Guia do requerimento precisa ser atualizado.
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
- **REGRA REGULATÓRIA (crítica):** NÃO citar prazo nem prorrogação da CFO 295
  em peça pública antes de publicação oficial — a Carla integra a comissão do
  CFO. Reassegurar por ângulo factual (dar entrada na documentação + taxa
  inicia o processo na regional; o preparo é preservado), nunca por promessa
  de prazo. Prorrogação **já publicada** (Res. CFO-SEC-310/2026, até
  05/07/2027) pode ser citada, sempre com a fonte e a nota *ad referendum*.
- "A Básica é pré-requisito da Avançada" vale **só para a via de formação**
  (art. 43); pela via da experiência, não (Res. 310, art. 2º).
- "**Nenhum curso habilita; quem decide é o Conselho**" é regra da **Trilha
  295 / Habilitação em Sedação** — NÃO cabe ao SAVO/SBV (que são certificados
  próprios). Nunca prometer habilitação.
  Em peças do SAVO/SBV **não** colocar rodapé "o registro da habilitação é
  decidido pelo Conselho" (a Carla vetou em 04/12/2026: isso vale para
  Habilitação Básica/Avançada, não para Suporte Básico/Avançado de Vida).
- **Frase-âncora da campanha SAVO (aprovada pela Carla, 04/12/2026):**
  *"Muitos colegas acham que se trata apenas de documentação. Não é. A
  odontologia mudou de patamar e passou a pedir estrutura e competência."*
  Complemento: *"A RDC 1002/2025 estabelece a estrutura. A CFO 295/2026
  confirma a competência."* Usar "documentação" (nunca "papelada" ou
  "auditoria", que soam como fiscalização) e sempre com "apenas"/"só".
- Existe a skill **headlines-nitro** (regras de marca/regulatórias da Carla):
  usar para headlines/títulos/chamadas. Sem emoji; local só "Rio de Janeiro";
  registro técnico, sonoro, sem gíria.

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

## Stories 10X — aprendizados das métricas (semana 02–04/12/2026)
- Interações devem pedir **opinião clínica sobre o caso, nunca autoavaliação**
  ("Sei o que fazer / Preciso revisar" teve 0 votos de 20 — o colega não se
  expõe, sabendo que a Carla vê quem votou). Quiz > barra de emoji.
- Link para YouTube no meio da sequência teve 0 toques: usar palavra-chave por
  DM ("Envie AULA por mensagem") + trecho curto da aula.
- Publicar **às 12h30 em ponto** (ou agendar): publicações às 13h30–14h30
  coincidiram com queda de alcance (Carla 76 → 40 → 24).
- Telas de impacto (cores alternadas, uma ideia por tela) retêm bem; tela densa
  (quadro comparativo) é onde mais se perde gente. Vídeo: odontologia nos 3
  primeiros segundos.
- Visualizadores que chegam ao fim recebem Direct individual da Carla (nome,
  sem citar a enquete), depois passagem ao Fabrício.

## Pendências / próximos passos
- **Definir e divulgar as datas telepresenciais** da turma de jan/2027.
- Comunicado de adiamento (5-6/12 → 22-23/01) já redigido; sem promessa de
  prazo do CFO.
- Prazo da CFO resolvido: 27/01/2027 (arts. 40 e 59), prorrogado para
  05/07/2027 pela Res. CFO-SEC-310/2026. Atualizar o Guia do requerimento
  (lista de alterações entregue em 15/12/2026; aguardando validação da Carla).
- Alinhar **títulos do corpo docente** da página com o Guia (ex.: Profª Dra.
  Carla Gamba + Board/Loyola; Luiz Alberto — Mestre em Saúde Coletiva; etc.).
- Checar discrepância do checkout: página anuncia 12× R$ 307; Kiwify calculava
  R$ 307,17 (17 centavos).
- (Opcional) Liberar Supabase na rede do ambiente + guardar `SUPABASE_SERVICE_KEY`
  como secret para consultas via CLI.
