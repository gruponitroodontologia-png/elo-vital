import os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif;color:#fff;position:relative;
background:radial-gradient(ellipse 80% 50% at 85% 100%,rgba(201,167,216,.45),rgba(201,167,216,0) 60%),radial-gradient(ellipse 70% 40% at 10% 0%,rgba(138,30,62,.45),rgba(0,0,0,0) 70%),#1A1A1E}
.top{position:absolute;left:90px;right:90px;top:170px;display:flex;justify-content:space-between;font-size:26px;letter-spacing:.22em;font-weight:600;color:#C9C3DA}
.col{position:absolute;left:90px;right:90px;top:330px;display:flex;flex-direction:column;align-items:flex-start;gap:34px}
.k{font-size:30px;letter-spacing:.2em;font-weight:700;color:#E0A93B;text-transform:uppercase}
h1{margin:0;font-size:92px;line-height:1.04;font-weight:900;letter-spacing:-1px}
h1 em{font-style:normal;color:#B9B6E3}
.p{font-size:44px;line-height:1.35;font-weight:500;color:#EDE7F0}
.p b{color:#fff;font-weight:800}
.red{display:inline-block;white-space:nowrap;font-size:70px;font-weight:900;text-transform:uppercase;padding:6px 32px 12px;transform:rotate(-4deg);box-shadow:0 12px 30px rgba(0,0,0,.45);background:#C8191C}
.big{font-size:230px;font-weight:900;line-height:.9;color:#fff}
.big small{font-size:90px}
.cards{display:flex;gap:28px;width:100%}
.card{flex:1;background:rgba(255,255,255,.08);border-radius:28px;padding:30px}
.card .n{font-size:120px;font-weight:900;line-height:1}
.card .t{font-size:32px;line-height:1.3;margin-top:10px;color:#E8E1EC}
.poll{width:100%;display:flex;flex-direction:column;gap:22px;margin-top:20px}
.opt{background:#fff;color:#2A2526;border-radius:24px;padding:30px 36px;font-size:44px;font-weight:700}
.chain{display:flex;flex-direction:column;gap:14px;width:100%}
.ch{border-radius:20px;padding:20px 30px;font-size:44px;font-weight:800}
.ref{position:absolute;left:90px;right:90px;bottom:250px;font-size:26px;color:#B7AFC2;line-height:1.4}
.ft{position:absolute;left:90px;right:90px;bottom:150px;border-top:4px dotted rgba(255,255,255,.3);padding-top:24px;display:flex;justify-content:space-between;font-size:28px;font-weight:600;color:#C9C3DA}
.ph{width:240px;height:240px;border-radius:50%;overflow:hidden;border:6px solid rgba(255,255,255,.1)}
.ph img{width:100%;height:100%;object-fit:cover}
.pill{background:#C8191C;border-radius:999px;padding:16px 40px;font-size:52px;font-weight:800}
.trace{width:900px}
</style></head><body>'''
TR='<svg class="trace" height="110" viewBox="0 0 700 110" preserveAspectRatio="none"><path d="M0 70 L60 70 L75 30 L90 95 L105 55 L150 70 L165 35 L180 92 L195 60 L250 70 L380 70 L392 18 L408 70 L540 70 L552 22 L568 70 L700 70" stroke="#C9C6F0" stroke-width="4" fill="none" opacity=".85"/></svg>'
def page(n,inner,ref=''):
    h=HEAD+f'<div class="top"><span>SAVO · AULA #13 NO AR</span><span>{n}/10</span></div><div class="col">{inner}</div>'
    if ref: h+=f'<div class="ref">{ref}</div>'
    h+='<div class="ft"><span>Profa. Carla Gamba, MSc</span><span>Grupo Nitro</span></div></body></html>'
    open(os.path.join(D,f's{n:02d}.html'),'w',encoding='utf8').write(h)
page(1,f'''<h1 style="font-size:150px">GASPING:</h1>
<div style="display:flex;flex-direction:column;gap:18px;align-items:flex-start"><span class="red" style="background:#6E0F19">o silêncio,</span><span class="red" style="background:#8A0E12">a falha,</span><span class="red" style="font-size:88px">a parada</span></div>
<div style="font-size:56px;font-weight:800;letter-spacing:.2em;color:#B9B6E3;margin-top:10px">VIA AÉREA</div>{TR}
<div style="display:flex;gap:34px;align-items:center;margin-top:20px"><div class="ph"><img src="carla-gamba.jpg"></div><div><div style="font-size:48px;font-weight:800">Já no ar</div><div class="pill" style="margin-top:12px;white-space:nowrap">no YouTube</div></div></div>''')
page(2,'''<div class="k">Enquete</div><h1>Paciente sedado faz inspirações <em>lentas, isoladas e irregulares</em>.</h1>
<div class="p">O que está acontecendo?</div>
<div class="poll"><div class="opt">Ele ainda respira</div><div class="opt">Está em parada</div></div>''')
page(3,'''<div class="k">Resposta</div><h1>Gasping: <em>parece respiração</em> e é parada.</h1>
<div class="p">Respiração agônica em <b>55%</b> das paradas presenciadas.</div>
<div class="p">Quem não responde e não respira normalmente, ou só tem gasping, está em parada: <b>iniciar a reanimação.</b></div>''','Eisenberg MS, Curr Opin Crit Care 2006 · AHA 2025')
page(4,"""<div class="k">Reconhecer se treina</div><h1>O ensino específico eleva o reconhecimento do gasping.</h1>
<div class="cards"><div class="card"><div class="n">43%</div><div class="t">antes do treino</div></div><div class="card" style="background:#8A0E12"><div class="n">75%</div><div class="t">depois do treino</div></div></div>
<div class="p">Reconhecer o gasping é parte do treinamento do <b>SAVO</b>.</div>""",'Perkins et al., Resuscitation 2006')
page(5,"""<div class="k">A habilidade se perde</div><h1>Sem treino, o resgate <em>demora mais</em>.</h1>
<div class="cards"><div class="card"><div class="n">~57 s</div><div class="t">tempo até a ventilação de resgate após o treino</div></div><div class="card" style="background:#8A0E12"><div class="n">~90 s</div><div class="t">4 meses depois</div></div></div>
<div class="p">A teoria orienta a decisão; a <b>simulação realística</b> automatiza o gesto.</div>""",'McCaw et al., Adv Simul 2023')
page(6,"""<div class="k">Suporte Avançado de Vida para a Odontologia</div><div class="big">SAV<span style="color:#B9B6E3">O</span></div>
<div class="cards"><div class="card"><div class="n">32 h</div><div class="t">16 teóricas, ao vivo</div></div><div class="card" style="background:#8A0E12"><div class="n">16 h</div><div class="t">de simulação realística</div></div></div>
<div class="p">A via aérea é o <b>fundamento do treinamento</b>: pelo menos dois terços do conteúdo.</div>""")
page(7,"""<div class="k">Do risco ao resgate</div><h1>No SAVO, a via aérea completa.</h1>
<div class="chain"><div class="ch" style="background:#4a4670">Anatomia e fisiologia</div><div class="ch" style="background:#5c5a8a">Ausculta e ruídos</div><div class="ch" style="background:#A50F12">Posicionamento e máscara</div><div class="ch" style="background:#8a1a1c">Dispositivos supraglóticos</div><div class="ch" style="background:#690D0E">Gasping e reanimação</div></div>""")
page(8,"""<div class="k">Resolução CFO 295/2026</div><h1>A norma <em>confirma</em> o caminho.</h1>
<div class="p"><b>Art. 15, § 2º:</b> formação e atualização em Suporte Avançado de Vida para a Odontologia, ou equivalente, para todos os níveis de sedação.</div>
<div class="p"><b>Art. 34:</b> SBV, SAVO e manejo de vias aéreas com dispositivos supraglóticos na Habilitação Básica.</div>""",'Exigência para quem realiza sedação · nenhum curso habilita, inclusive o nosso')
page(9,"""<div class="k">Quem ensina é quem pratica o resgate</div><h1>Turma de <em>até 20 colegas</em>.</h1>
<div class="p">Equipe multiprofissional com vivência em sedação, emergências e terapia intensiva.</div>
<div class="pill" style="font-size:44px">savo.gruponitro.com.br</div>
<div class="p">WhatsApp <b>(21) 93500-3307</b></div>""")
page(10,f"""<h1 style="font-size:110px">Já no ar:<br><em>a Aula #13.</em></h1>
<div class="p">O caminho gratuito começa no YouTube. O aprofundamento está no <b>SAVO</b>.</div>{TR}
<div style="display:flex;gap:34px;align-items:center"><div class="ph"><img src="carla-gamba.jpg"></div><div class="pill" style="white-space:nowrap;font-size:42px">SAVO · link na bio</div></div>""")
