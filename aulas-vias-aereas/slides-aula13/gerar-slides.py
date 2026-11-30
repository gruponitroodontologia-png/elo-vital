# Gera os slides novos da Aula #13 (HTML 1920x1080, visual da série)
HEAD='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../esquemas-crianca/base.css"><style>
.wrap{position:absolute;left:96px;top:100px;right:96px}
.card{background:#fff;border-radius:24px;padding:28px 32px;box-shadow:0 10px 30px rgba(105,13,14,.07)}
.card h3{font-size:34px;color:var(--wine);font-weight:800;line-height:1.1}
.card p{font-size:23px;line-height:1.42;margin-top:12px}
.k{font-size:19px;letter-spacing:.16em;color:var(--gold);font-weight:700;text-transform:uppercase}
.big{white-space:nowrap;font-size:118px;font-weight:800;color:var(--wine);line-height:1}
.big small{font-size:40px;font-weight:700}
.quote{font-size:34px;font-weight:700;color:var(--wine);border-left:8px solid var(--gold);padding:8px 0 8px 26px;line-height:1.32}
.dark{background:radial-gradient(circle at 75% 40%,#8a1a1c 0%,#690D0E 45%,#3f0708 100%)!important;color:#FBEDED}
.dark h1{color:#fff}.dark .top,.dark .num,.dark .refs{color:rgba(251,237,237,.72)}
.bar{height:46px;border-radius:12px;display:flex;align-items:center;padding:0 18px;color:#fff;font-weight:700;font-size:22px}
svg text{font-family:Poppins}
%CSS%
</style></head><body%BODY%>'''
def page(name,top,num,inner,refs='',css='',dark=False):
    h=HEAD.replace('%CSS%',css).replace('%BODY%',' class="dark"' if dark else '')
    h+=f'<div class="top">{top}</div>' if top else ''
    h+=inner
    if refs: h+=f'<div class="refs">{refs}</div>'
    if num: h+=f'<div class="num">{num}</div>'
    open(name,'w',encoding='utf8').write(h+'</body></html>')

# 1 · CAPA
page('s01-capa.html','',0,'''
<img src="img/perfil.png" style="position:absolute;right:30px;top:0;height:1080px;opacity:.97">
<div style="position:absolute;left:96px;top:52px;right:96px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.2em;text-transform:uppercase;color:rgba(251,237,237,.75);font-weight:500"><span>Aula #13 · Projeto Cultura de Segurança</span><span>Grupo Nitro</span></div>
<div style="position:absolute;left:96px;right:860px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
 <div style="font-size:28px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#C9C9E6;margin-bottom:18px">Via aérea: prevenir, manejar e resgatar</div>
 <h1 style="font-size:78px;line-height:1.06;color:#fff">Do reconhecimento à resposta, no adulto e na criança.</h1>
 <div style="width:140px;height:6px;background:#A5A5D3;border-radius:3px;margin:40px 0 34px"></div>
 <p style="font-size:32px;color:#FBEDED">Profa. Carla Gamba, MSc</p>
</div>''',dark=True)

# 3 · ESCUTA E LIMITE
page('s03-escuta.html','AULA #13 · RECONHECER PARA PREVENIR',3,'''
<div class="wrap"><div class="kick" style="margin-top:14px">Monitorização respiratória</div><h1>O monitor escuta; a equipe reconhece e decide.</h1></div>
<img src="img/pretraq.png" style="position:absolute;left:40px;top:290px;height:700px">
<div style="position:absolute;left:820px;right:96px;top:320px;display:grid;gap:26px">
 <div class="card"><div class="k">Fukayama e Yagiela, 2006</div><h3 style="margin-top:8px">Estetoscópio pré-traqueal</h3>
 <p>O monitor respiratório de melhor custo-efetividade e mais rápido: o único que detecta rapidamente a <b style="color:var(--wine)">obstrução parcial</b> e as <b style="color:var(--wine)">secreções</b>.</p></div>
 <div class="card" style="display:flex;gap:34px;align-items:center"><div class="big">34<small> s</small></div>
 <div><div class="k">Cooper e Cullen, 1990</div><p style="margin-top:8px">Tempo médio para a equipe perceber a interrupção silenciosa do som do estetoscópio (320 interrupções durante anestesias).</p></div></div>
</div>''','Fukayama H, Yagiela JA. Int Dent J 2006 · Cooper JB, Cullen DJ. J Clin Monit 1990 · o estudo interrompeu o som; não mediu apneias reais')

# 4 · RESERVA
def barrow(lbl,s,mx,c):
    w=int(1000*s/mx); return f'<div style="display:grid;grid-template-columns:300px 1fr;align-items:center;gap:20px;margin-top:16px"><div style="font-size:24px;font-weight:600">{lbl}</div><div class="bar" style="width:{w}px;background:{c}">{s} s</div></div>'
page('s04-reserva.html','AULA #13 · PREVENIR',4,f'''
<div class="wrap"><div class="kick" style="margin-top:14px">Reserva de oxigênio</div><h1>Prevenir começa pela reserva.</h1></div>
<div class="card" style="position:absolute;left:96px;right:96px;top:300px">
 <div class="k">Tempo de apneia até SpO₂ 90%, após pré-oxigenação</div>
 <div style="font-size:24px;color:var(--mute);margin-top:18px;font-weight:600">Criança · Patel et al., 1994</div>
 {barrow('Lactente',96,382,'#A50F12')}{barrow('Adolescente',382,382,'#690D0E')}
 <div style="font-size:24px;color:var(--mute);margin-top:30px;font-weight:600">Adulto · Jense et al., 1991</div>
 {barrow('Peso adequado',364,382,'#690D0E')}{barrow('Obeso',247,382,'#8a3a3b')}{barrow('Obeso mórbido',163,382,'#A50F12')}
</div>
<div class="quote" style="position:absolute;left:96px;right:96px;top:880px;font-size:30px">O oxigênio suplementar amplia a reserva e retarda a queda da saturação: a hipoventilação pode progredir com o oxímetro ainda normal. Oxigênio exige escuta.</div>''',
'Patel R et al. Can J Anaesth 1994 · Jense HG et al. Anesth Analg 1991 · Bastos D, Ceccon S. Manual Avançado de Via Aérea: adulto e pediátrico')

# 6 · RUÍDO E CONDUTA + CRIANÇA × IDOSO EDÊNTULO
page('s06-ruido-conduta.html','AULA #13 · MANEJAR',6,'''
<div class="wrap"><div class="kick" style="margin-top:14px">O que cada ruído pede</div><h1>A cada ruído, uma conduta.</h1></div>
<div style="position:absolute;left:96px;top:290px;width:640px;display:grid;gap:16px">
 <div class="card" style="padding:20px 26px"><div class="k">Ronco</div><p style="margin-top:4px">Reposicionar: elevação do mento e anteriorização da mandíbula.</p></div>
 <div class="card" style="padding:20px 26px"><div class="k">Gorgolejo</div><p style="margin-top:4px">Aspirar.</p></div>
 <div class="card" style="padding:20px 26px"><div class="k">Estridor · laringoespasmo</div><p style="margin-top:4px">Oxigênio, pressão positiva, medicação de emergência (Rasheed, 2024).</p></div>
 <div class="card" style="padding:20px 26px"><div class="k">Sibilo · broncoespasmo</div><p style="margin-top:4px">Oxigênio, pressão positiva, medicação de emergência.</p></div>
</div>
<div style="position:absolute;left:780px;right:96px;top:290px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div class="card" style="padding:22px 26px"><div class="k">Criança</div><h3 style="margin-top:6px;font-size:30px">Língua volumosa, occipício proeminente</h3>
 <div style="height:330px;overflow:hidden;margin-top:6px;border-radius:16px;background:linear-gradient(135deg,#F3F2F8,#E6E5F0)"><img src="img/sagital-crianca.png" style="width:100%;margin-top:-60px"></div>
 <p style="font-size:21px">Sedação em odontopediatria com cateter nasal: elevação da mandíbula em <b style="color:var(--wine)">10 de 15</b> crianças (Sago et al., 2021).</p></div>
 <div class="card" style="padding:22px 26px"><div class="k">Idoso edêntulo</div><h3 style="margin-top:6px;font-size:30px">Perda da dimensão vertical</h3>
 <div style="height:330px;overflow:hidden;margin-top:6px;border-radius:16px;background:linear-gradient(135deg,#F3F2F8,#E6E5F0)"><img src="img/sagital-edentulo.png" style="width:100%;margin-top:-60px"></div>
 <p style="font-size:21px">Sem as próteses, o índice de apneia e hipopneia subiu de <b style="color:var(--wine)">11 para 17</b>/h (Bucca et al., 2006). A ausência de dentes prediz ventilação difícil com máscara (Langeron et al., 2000).</p></div>
</div>''','Sago T et al. J Oral Maxillofac Surg 2021 · Bucca C et al. 2006 · Langeron O et al. Anesthesiology 2000 · Rasheed MA et al. 2024 · esquemas ilustrativos, fora de escala')

# 8 · MÁSCARA
page('s08-mascara.html','AULA #13 · MANEJAR',8,'''
<div class="wrap"><div class="kick" style="margin-top:14px">Ventilação com máscara</div><h1>Duas mãos na máscara: uma segunda pessoa no balão.</h1></div>
<img src="img/bvm.png" style="position:absolute;left:96px;top:330px;height:600px">
<div style="position:absolute;left:880px;right:96px;top:340px">
 <div class="k">Ventilação inadequada com máscara · Joffe et al., 2010</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:20px">
  <div class="card" style="text-align:center"><div class="big" style="color:#A50F12">14%</div><p>uma mão</p></div>
  <div class="card" style="text-align:center"><div class="big">5%</div><p>duas mãos</p></div>
 </div>
 <div class="quote" style="margin-top:40px">O primeiro recurso é humano: a equipe treinada.</div>
</div>''','Joffe AM et al. Anesthesiology 2010')

# 9b · SUPRAGLÓTICOS
page('s09b-supragloticos.html','AULA #13 · RESGATAR',"9b",'''
<div class="wrap"><div class="kick" style="margin-top:14px">Dispositivos supraglóticos</div><h1>O resgate depende do treino com o dispositivo disponível.</h1></div>
<div style="position:absolute;left:96px;right:96px;top:340px;display:grid;grid-template-columns:1fr 1fr;gap:34px">
 <div class="card"><div class="k">Em manequim, profissionais sem experiência · Kuwahara et al., 2013</div>
  <div style="display:flex;gap:60px;margin-top:26px;align-items:flex-end">
   <div><div class="big">14<small> s</small></div><p>i-gel</p></div>
   <div><div class="big" style="color:#8a7f9b">38<small> s</small></div><p>máscara laríngea clássica</p></div></div></div>
 <div class="card"><div class="k">Sem treino · McCaw et al., 2023</div>
  <div style="display:flex;gap:30px;margin-top:26px;align-items:flex-end">
   <div><div class="big" style="color:#8a7f9b">~57<small> s</small></div><p>após o treino</p></div>
   <div style="font-size:60px;color:var(--gold);font-weight:800;padding-bottom:40px">→</div>
   <div><div class="big" style="color:#A50F12">~90<small> s</small></div><p>4 meses depois</p></div></div>
  <p style="color:var(--mute)">tempo até a ventilação de resgate</p></div>
</div>''','Kuwahara et al. Masui 2013 · McCaw et al. Adv Simul 2023')

# 10 · DA OBSTRUÇÃO AO GASPING
steps=[('Ruídos','ronco · gorgolejo · estridor','#A5A5D3'),('Silêncio','obstrução completa ou apneia','#8a7f9b'),('Hipoxemia','','#A50F12'),('Bradicardia','','#8a1a1c'),('Parada','','#690D0E'),('Gasping','respiração agônica','#3f0708')]
ch=''.join(f'<div style="flex:1;background:{c};color:#fff;border-radius:20px;padding:26px 18px;text-align:center"><div style="font-size:30px;font-weight:800">{a}</div><div style="font-size:19px;margin-top:6px;opacity:.9">{b}</div></div>'+('<div style="font-size:44px;color:var(--gold);font-weight:800;align-self:center">›</div>' if i<5 else '') for i,(a,b,c) in enumerate(steps))
page('s10-obstrucao-gasping.html','AULA #13 · RESGATAR',10,f'''
<div class="wrap"><div class="kick" style="margin-top:14px">A sequência asfíxica</div><h1>Da obstrução ao gasping.</h1></div>
<div style="position:absolute;left:96px;right:96px;top:340px;display:flex;gap:12px">{ch}</div>
<div style="position:absolute;left:96px;right:96px;top:600px;display:grid;grid-template-columns:1fr 1.3fr;gap:34px">
 <div class="card"><div class="big">71%</div><p>das paradas pediátricas extra-hospitalares têm causa não cardíaca (Kitamura et al., 2010).</p></div>
 <div class="card"><div class="k">Gasping</div><p style="font-size:27px">Inspirações lentas, irregulares, isoladas, separadas por longos silêncios. O estetoscópio escuta as fases anteriores, quando ainda há tempo de reverter.</p></div>
</div>''','Kitamura T et al. Lancet 2010 · Tomori Z, Javorka K, 1990')

# 12 · SAV NA ODONTOLOGIA
page('s12-dals.html','AULA #13 · SUPORTE DE VIDA',12,'''
<div class="wrap"><div class="kick" style="margin-top:14px">Dental Advanced Life Support · Coreia do Sul</div><h1>Suporte avançado de vida específico para a Odontologia.</h1></div>
<div style="position:absolute;left:96px;right:96px;top:340px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px">
 <div class="card"><div class="big">65,6%</div><p>de 181 dentistas já viveram uma emergência médica no consultório.</p></div>
 <div class="card"><div class="big">4,86<small>/10</small></div><p>confiança média para manejar a emergência.</p></div>
 <div class="card"><div class="k">O programa</div><p style="font-size:26px">Desde 2015 · baseado em simulação · 9 horas · certificação válida por 2 anos.</p></div>
</div>
<div class="quote" style="position:absolute;left:96px;right:96px;top:760px">Da realidade clínica nasceu a formação: o resgate é uma competência treinável.</div>''','Kim S. J Dent Anesth Pain Med 2026')

# 13 · PSP
page('s13-psp.html','AULA #13 · CULTURA DE SEGURANÇA',13,'''
<div class="wrap"><div class="kick" style="margin-top:14px">Plano de Segurança do Paciente</div><h1>A segurança se organiza em protocolo.</h1></div>
<div style="position:absolute;left:96px;right:96px;top:340px;display:grid;grid-template-columns:1fr 80px 1fr 80px 1fr;align-items:stretch">
 <div class="card"><div class="k">Lo et al., 2025</div><h3 style="margin-top:8px">Falta de protocolo</h3><p>causa mais comum dos eventos adversos odontológicos.</p></div>
 <div style="font-size:60px;color:var(--gold);font-weight:800;align-self:center;text-align:center">→</div>
 <div class="card"><div class="k">ANVISA</div><h3 style="margin-top:8px">RDC 1002/2025</h3><p>estabelece o caminho: o PSP do consultório.</p></div>
 <div style="font-size:60px;color:var(--gold);font-weight:800;align-self:center;text-align:center">→</div>
 <div class="card" style="background:var(--wine);color:#fff"><div class="k">CFO</div><h3 style="margin-top:8px;color:#fff">Resolução 295/2026</h3><p>confirma o destino.</p></div>
</div>
<div class="quote" style="position:absolute;left:96px;right:96px;top:720px">"O cirurgião-dentista deverá estar apto a prevenir, reconhecer, manejar e resgatar."<div style="font-size:22px;color:var(--mute);font-weight:500;margin-top:8px">CFO 295/2026, art. 11, § 1º</div></div>''','Lo et al. J Am Dent Assoc 2025 · ANVISA, RDC nº 1.002/2025 · CFO, Resolução nº 295/2026')

# 14 · BASE DO SAV E NOVA PREMISSA
page('s14-premissa.html','AULA #13 · CAMINHOS E NOVA PREMISSA',14,'''
<img src="img/perfil.png" style="position:absolute;right:-40px;top:0;height:1080px;opacity:.38">
<div class="wrap" style="right:820px"><div class="kick" style="margin-top:14px;color:#C9C9E6">Via aérea: a base do suporte avançado de vida em Odontologia</div><h1 style="font-size:58px">Sem ventilação eficaz, nenhuma outra etapa do resgate se sustenta.</h1></div>
<div style="position:absolute;left:96px;right:820px;top:470px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div style="background:rgba(255,255,255,.1);border-radius:22px;padding:24px 26px"><div class="k">Teoria</div><p style="font-size:23px;line-height:1.4;margin-top:8px">Anatomia, fisiologia e raciocínio clínico que antecipam a deterioração. <b style="color:#F3D9A4">Orienta a decisão.</b></p></div>
 <div style="background:rgba(255,255,255,.1);border-radius:22px;padding:24px 26px"><div class="k">Prática</div><p style="font-size:23px;line-height:1.4;margin-top:8px">Habilidade psicomotora que decai sem treino em 4 a 6 meses. <b style="color:#F3D9A4">Automatiza o gesto.</b></p></div>
</div>
<div style="position:absolute;left:96px;right:820px;top:720px;font-size:30px;font-weight:700;color:#fff;line-height:1.35;border-left:8px solid var(--gold);padding-left:24px">Nova premissa: o resgate é uma competência treinável, e a cultura de segurança transforma o conhecimento individual em proteção para cada paciente.</div>
<div style="position:absolute;left:96px;right:820px;top:900px;font-size:21px;color:#E9D3D3">SAVO · Suporte Avançado de Vida para a Odontologia · savo.gruponitro.com.br<br>Nenhum curso habilita, inclusive o nosso: o curso confere certificado e carga horária; a decisão compete ao Conselho.</div>''',
'McCaw et al. 2023 · Chan et al. 2023',dark=True)
print('ok')
