from pathlib import Path
import os
import re
import subprocess
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether, Image)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from content_loader import load_document

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get('DOSSIE_OUTPUT_DIR', ROOT / 'PDFs'))
SRC = ROOT / 'fontes' / 'diagramas'
OUT.mkdir(parents=True, exist_ok=True)
SRC.mkdir(parents=True, exist_ok=True)

pdfmetrics.registerFont(TTFont('TimesDossie', r'C:\Windows\Fonts\times.ttf'))
pdfmetrics.registerFont(TTFont('TimesDossie-Bold', r'C:\Windows\Fonts\timesbd.ttf'))

INK = colors.black
BLUE = colors.black
TEAL = colors.HexColor('#F2F2F2')
PALE = colors.white
MUTED = colors.black
ORANGE = colors.HexColor('#777777')
WHITE = colors.white

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle', fontName='TimesDossie-Bold', fontSize=16, leading=20,
                          textColor=INK, spaceAfter=12, alignment=TA_CENTER))
styles.add(ParagraphStyle(name='SubTitleX', fontName='TimesDossie', fontSize=12, leading=18,
                          textColor=INK, spaceAfter=8, alignment=TA_CENTER))
styles.add(ParagraphStyle(name='H1X', fontName='TimesDossie-Bold', fontSize=12, leading=18,
                          textColor=INK, spaceBefore=10, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle(name='H2X', fontName='TimesDossie-Bold', fontSize=12, leading=18,
                          textColor=INK, spaceBefore=7, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name='BodyX', fontName='TimesDossie', fontSize=12, leading=18,
                          textColor=INK, alignment=TA_JUSTIFY, firstLineIndent=12.5*mm, spaceAfter=6))
styles.add(ParagraphStyle(name='SmallX', fontName='TimesDossie', fontSize=10, leading=12,
                          textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name='CellX', fontName='TimesDossie', fontSize=9, leading=11,
                          textColor=INK))
styles.add(ParagraphStyle(name='CellHeadX', fontName='TimesDossie-Bold', fontSize=9, leading=11,
                          textColor=INK))

def para(text, style='BodyX'):
    return Paragraph(text, styles[style])

def on_page(canvas, doc):
    canvas.saveState()
    w, h = doc.pagesize
    canvas.setFont('TimesDossie', 10)
    canvas.setFillColor(INK)
    canvas.drawRightString(w-20*mm, h-20*mm, f'{doc.page}')
    canvas.restoreState()

def table(rows, widths=None):
    converted=[]
    for ri,row in enumerate(rows):
        converted.append([para(str(c), 'CellHeadX' if ri==0 else 'CellX') for c in row])
    t=Table(converted, colWidths=widths, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E5E5E5')),('TEXTCOLOR',(0,0),(-1,0),INK),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,PALE]),
        ('GRID',(0,0),(-1,-1),0.5,colors.black),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),
        ('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    return t

def wrap_draw_text(text, font_name, font_size, max_width):
    words=str(text).split()
    rows=[]
    current=''
    for word in words:
        candidate=(current+' '+word).strip()
        if current and pdfmetrics.stringWidth(candidate,font_name,font_size)>max_width:
            rows.append(current); current=word
        else:
            current=candidate
    if current: rows.append(current)
    return rows or ['']

def centered_draw_text(d, x, y, w, h, text, font_size=19):
    size=font_size
    while size>=13:
        rows=wrap_draw_text(text,'TimesDossie',size,w-12)
        leading=size*1.12
        if len(rows)*leading<=h-6:
            break
        size-=1
    leading=size*1.12
    baseline=y+h/2+(len(rows)-1)*leading/2-size*.35
    for row in rows:
        text_width=pdfmetrics.stringWidth(row,'TimesDossie',size)
        d.add(String(x+(w-text_width)/2,baseline,row,fontName='TimesDossie',fontSize=size,fillColor=INK))
        baseline-=leading

def box(d, x, y, w, h, title, lines=(), fill=TEAL):
    d.add(Rect(x,y,w,h,rx=0,ry=0,fillColor=fill,strokeColor=INK,strokeWidth=1.0))
    inset=7
    readable_title=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',str(title)).replace('_',' ')
    title_size=22 if w>=110 else 18
    title_rows=wrap_draw_text(readable_title,'TimesDossie-Bold',title_size,w-2*inset)
    max_title_rows=2 if h>=60 else 1
    while (len(title_rows)>max_title_rows or len(title_rows)*title_size*1.12>h*.72) and title_size>12:
        title_size-=1
        title_rows=wrap_draw_text(readable_title,'TimesDossie-Bold',title_size,w-2*inset)
    title_leading=title_size*1.15
    yy=y+h-title_size-5
    for row in title_rows:
        d.add(String(x+inset,yy,row,fontName='TimesDossie-Bold',fontSize=title_size,fillColor=INK))
        yy-=title_leading
    available=max(0,yy-y-5)
    body_size=21
    body_rows=[]
    while body_size>=12 and available>0:
        body_rows=[]
        for line in lines:
            body_rows.extend(wrap_draw_text(line,'TimesDossie',body_size,w-2*inset))
        if len(body_rows)*body_size*1.12<=available:
            break
        body_size-=1
    if body_size<12 or available<=0:
        body_rows=[]
    yy-=4
    for row in body_rows:
        d.add(String(x+inset,yy,row,fontName='TimesDossie',fontSize=body_size,fillColor=INK))
        yy-=body_size*1.12

def edge(d, x1,y1,x2,y2,label=''):
    d.add(Line(x1,y1,x2,y2,strokeColor=INK,strokeWidth=.8))
    import math
    ang=math.atan2(y2-y1,x2-x1); size=5
    p1=(x2-size*math.cos(ang-.45),y2-size*math.sin(ang-.45))
    p2=(x2-size*math.cos(ang+.45),y2-size*math.sin(ang+.45))
    d.add(Polygon([x2,y2,p1[0],p1[1],p2[0],p2[1]],fillColor=INK,strokeColor=INK))
    if label: d.add(String((x1+x2)/2+3,(y1+y2)/2+3,label,fontName='TimesDossie',fontSize=20,fillColor=INK))

def diagram(kind):
    graphviz_sources={
        'classes':['10-diagrama-classes-identidade-visao-1.dot', '10-diagrama-classes-identidade-visao-2.dot', '10-diagrama-classes-agenda-visao-1.dot', '10-diagrama-classes-agenda-visao-2.dot'],
        'object':['11-diagrama-objetos.dot'],
        'communication':['15-diagrama-comunicacao.dot'],
        'components':['19-diagrama-componentes.dot'],
        'deployment':['20-diagrama-implantacao.dot'],
        'erd':['21-der-logico-visao-1.dot', '21-der-logico-visao-2.dot', '21-der-logico-visao-3.dot', '21-der-logico-visao-4.dot', '21-der-logico-visao-5.dot'],
    }
    if kind in graphviz_sources:
        renderer=Path(__file__).with_name('render_graphviz.mjs')
        node=Path(r'C:\Users\MICRO\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe')
        images=[]
        for source_name in graphviz_sources[kind]:
            dot_path=SRC/source_name
            png_path=SRC/(dot_path.stem+'.png')
            subprocess.run([str(node),str(renderer),str(dot_path),str(png_path),'dot'],check=True)
            images.append(Image(str(png_path),width=440,height=510,kind='proportional'))
        return images if len(images)>1 else images[0]
    W,H=(640,540) if kind.startswith('seq') else (790,390)
    d=Drawing(W,H)
    if kind=='context':
        box(d,295,135,205,115,'Plataforma Psicologia Integrada',('Acesso e administração','Vínculos e agenda','Atendimento mínimo + auditoria'),fill=TEAL)
        box(d,25,270,145,60,'Administrador',('gestão e auditoria',),fill=PALE); edge(d,170,295,300,220,'administra')
        box(d,25,155,145,60,'Psicólogo',('perfil, agenda, vínculo',),fill=PALE); edge(d,170,185,295,185,'atua')
        box(d,25,40,145,60,'Atendente',('cadastro restrito',),fill=PALE); edge(d,170,70,300,150,'apoia')
        box(d,610,250,155,65,'Serviço de notificação',('confirma/cancela',),fill=PALE); edge(d,500,225,610,275,'')
        d.add(String(520,230,'envia aviso',fontName='TimesDossie',fontSize=17,fillColor=INK))
        box(d,610,100,155,65,'Cliente (link de oferta)',('token restrito; sem conta',),fill=PALE); edge(d,500,155,610,135,'')
        d.add(String(510,178,'confirma oferta',fontName='TimesDossie',fontSize=17,fillColor=INK))
    elif kind=='usecases':
        from reportlab.graphics.shapes import Circle, Ellipse
        W,H=640,500; d=Drawing(W,H)
        d.add(Rect(150,42,440,408,fillColor=WHITE,strokeColor=INK,strokeWidth=1.2))
        d.add(String(345,430,'PPI',fontName='TimesDossie-Bold',fontSize=18,fillColor=INK))
        usecases=[(175,375,'Gerenciar contas e papéis'),(390,375,'Consultar auditoria'),
                  (175,310,'Manter perfil profissional'),(390,310,'Gerenciar vínculos'),
                  (175,245,'Gerenciar disponibilidade'),(390,245,'Gerenciar agendamento'),
                  (175,180,'Registrar resultado mínimo'),(390,180,'Gerenciar lista de espera'),
                  (175,115,'Verificar autorização'),(390,115,'Ofertar horário compatível')]
        centers={}
        for x,y,label in usecases:
            d.add(Ellipse(x+94,y+20,94,23,fillColor=WHITE,strokeColor=INK,strokeWidth=1))
            centered_draw_text(d,x,y+3,188,34,label,font_size=18)
            centers[label]=(x+94,y+20)
        actors=[(18,390,'Administrador'),(18,283,'Psicólogo'),(600,286,'Atendente'),(600,148,'Cliente / link'),(600,95,'Notificação')]
        for x,y,label in actors:
            cx=x+20
            d.add(Circle(cx,y+25,6,fillColor=WHITE,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx,y+19,cx,y+2,strokeColor=INK,strokeWidth=1.1)); d.add(Line(cx-9,y+13,cx+9,y+13,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx,y+2,cx-7,y-6,strokeColor=INK,strokeWidth=1.1)); d.add(Line(cx,y+2,cx+7,y-6,strokeColor=INK,strokeWidth=1.1))
            label_x=630 if x>150 else max(0,x-5)
            d.add(String(label_x,y+10 if x>150 else y-20,label,fontName='TimesDossie',fontSize=12,fillColor=INK))
        # UML actor associations are plain lines and end at oval borders.
        for x1,y1,x2,y2 in [(58,415,175,395),(58,308,175,330),(58,300,175,265),
                            (620,311,578,310),(620,173,578,200),(620,120,578,135)]:
            d.add(Line(x1,y1,x2,y2,strokeColor=INK,strokeWidth=.8))
        # Reusable authorization is included in the appointment use case.
        # A compatible opening extends the wait-list flow when one exists.
        d.add(Line(390,265,363,135,strokeColor=INK,strokeWidth=.8,strokeDashArray=[3,2]))
        d.add(String(300,230,'«include»',fontName='TimesDossie',fontSize=12,fillColor=INK))
        d.add(Line(484,161,484,180,strokeColor=INK,strokeWidth=.8,strokeDashArray=[3,2]))
        d.add(Polygon([484,180,480,173,488,173],fillColor=INK,strokeColor=INK))
        d.add(String(397,165,'«extend»',fontName='TimesDossie',fontSize=12,fillColor=INK))
        d.scale(.64,.64); d.width=455; d.height=320; return d
    elif kind=='classes':
        boxes=[(5,285,'Usuario',['id; email; hashSenha','status; autenticar()']),
               (163,285,'Papel',['id; nome']), (321,285,'Permissao',['codigo; descricao']),
               (479,285,'PerfilPsicologo',['registro; atualizarPerfil()']), (637,285,'Cliente',['id; status']),
               (5,175,'VinculoProfissional',['inicio; fim; status','encerrar()']), (163,175,'AreaAtuacao',['nome']),
               (321,175,'Disponibilidade',['inicio; fim','validarIntervalo()']), (479,175,'Agendamento',['intervalo; estado','confirmar(); cancelar()']),
               (637,175,'Atendimento',['resultado; horarios','registrarConclusao()']),
               (5,65,'EntradaListaEspera',['preferencia; situacao']), (163,65,'OfertaHorario',['profissional; intervalo','hashToken; expiraEm; estado']),
               (321,65,'RegistroAuditoria',['instante; acao; alvo; resultado'])]
        for x,y,n,ls in boxes: box(d,x,y,145,72,n,ls)
        for a,b,l in [((150,321),(163,321),'N:M'),((308,321),(321,321),'N:M'),((550,285),(550,247),'1:0..1'),
                      ((637,175),(550,247),'cliente'),((479,175),(479,247),'1:*'),((163,175),(163,137),'area'),
                      ((150,101),(163,101),'1:N'),((163,137),(479,247),'profissional'),
                      ((308,101),(479,175),'disponibilidade'),((479,175),(637,175),'origina 0..1'),
                      ((150,101),(321,101),'audita'),((150,321),(150,247),'1:N'),((235,101),(479,175),'converte em')]: edge(d,*a,*b,l)
    elif kind=='object':
        specs=[(30,230,'u1:Usuario',['email=ana@ppi.test','status=ATIVO']), (220,230,'p1:PerfilPsicologo',['registro=CRP-fictício']),
               (420,230,'c1:Cliente',['nome=Pessoa Fictícia']), (220,80,'v1:Vinculo',['status=ATIVO']),
               (420,80,'a1:Agendamento',['status=CONFIRMADO','intervalo=10:00-10:50']),
               (610,80,'l1:EntradaListaEspera',['status=AGUARDANDO'])]
        for x,y,n,ls in specs: box(d,x,y,155,67,n,ls)
        for a,b,l in [((185,263),(220,263),'perfil'),((300,230),(300,147),'profissional'),((420,230),(340,147),'cliente'),((375,113),(420,113),'agenda'),((575,113),(610,113),'vaga livre')]: edge(d,*a,*b,l)
    elif kind.startswith('seq'):
        if kind=='seq_login':
            parts=['Usuario','TelaLogin','Autenticacao','UsuarioRepo','Auditoria']
            xs=[25,150,275,400,525]
            messages=[(0,1,'credenciais'),(1,2,'autenticar()'),(2,3,'buscar conta'),(3,2,'conta/hash'),(2,4,'auditar'),(2,1,'resposta')]
        elif kind=='seq_agenda':
            parts=['Psicologo','AgendaUI','AgendaService','AgendamentoRepo','Notificacao']
            xs=[25,150,275,400,525]
            messages=[(0,1,'solicitar'),(1,2,'validar acesso'),(2,3,'verificar vaga'),(3,2,'resultado'),(2,3,'reservar'),(2,4,'auditar/avisar'),(2,1,'resultado')]
        else:
            parts=['Atendente','Cliente','ListaEsperaUI','EsperaService','AgendamentoRepo','Notificacao']
            xs=[10,115,220,325,430,535]
            messages=[(0,2,'registrar'),(2,3,'salvar'),(3,4,'buscar vaga'),(3,5,'enviar link'),(1,2,'confirmar'),(2,3,'validar token'),(3,4,'revalidar'),(3,2,'resultado')]
        for x,n in zip(xs,parts):
            width=92 if len(parts)==6 else 105
            box(d,x,475,width,48,n,(),fill=TEAL); d.add(Line(x+width/2,475,x+width/2,60,strokeColor=MUTED,strokeWidth=.6,strokeDashArray=[3,3]))
        y=445
        for src,dst,m in messages:
            offset=46 if len(parts)==6 else 52
            edge(d,xs[src]+offset,y,xs[dst]+offset,y-12,m); y-=44
        alt_y=max(25,y-15)
        if kind=='seq_login': alt_text='Alternativa: credencial inválida ou conta bloqueada → resposta genérica; não emitir sessão.'
        elif kind=='seq_agenda': alt_text='Alternativa: sem permissão, vínculo ou horário livre → recusar; auditar; não reservar.'
        else: alt_text='Alternativa: token inválido/expirado, recusa ou vaga ocupada → não converter.'
        d.add(Rect(20,alt_y,600,36,fillColor=PALE,strokeColor=BLUE)); d.add(String(28,alt_y+12,alt_text,fontName='TimesDossie',fontSize=14,fillColor=INK))
    elif kind=='communication':
        points=[(90,230,'Psicólogo'),(260,300,'AgendaUI'),(430,225,'AgendaService'),(620,300,'Repositorio'),(620,100,'Auditoria'),(300,80,'Notificador')]
        for x,y,n in points: box(d,x,y,115,46,n,(),fill=TEAL)
        for (a,b,l) in [((205,253),(260,323),'1 solicitar'),((375,323),(430,248),'2 validar'),((545,248),(620,323),'3 consultar conflito'),((485,225),(620,146),'4 registrar resultado'),((430,225),(415,126),'5 publicar evento')]: edge(d,*a,*b,l)
    elif kind=='activity':
        from reportlab.graphics.shapes import Circle, Ellipse
        d=Drawing(640,720)
        # Three swimlanes name the accountable parties, as requested by the AV3.
        for x,w,label in [(15,185,'Solicitante'),(205,250,'Aplicação / domínio'),(460,165,'Adaptadores')]:
            d.add(Rect(x,30,w,635,fillColor=WHITE,strokeColor=colors.HexColor('#888888'),strokeWidth=.8))
            d.add(String(x+8,642,label,fontName='TimesDossie-Bold',fontSize=15,fillColor=INK))
        def activity_box(x,y,w,h,label):
            d.add(Rect(x,y,w,h,rx=6,ry=6,fillColor=WHITE,strokeColor=INK,strokeWidth=1))
            centered_draw_text(d,x+3,y+3,w-6,h-6,label,font_size=17)
        def diamond(x,y,label):
            d.add(Polygon([x,y+24,x+57,y,x,y-24,x-57,y],fillColor=WHITE,strokeColor=INK,strokeWidth=1))
            centered_draw_text(d,x-48,y-13,96,26,label,font_size=13)
        def flow(x1,y1,x2,y2,label=None,lx=None,ly=None):
            edge(d,x1,y1,x2,y2)
            if label: d.add(String(lx,ly,label,fontName='TimesDossie',fontSize=13,fillColor=INK))
        d.add(Circle(108,610,7,fillColor=INK,strokeColor=INK))
        activity_box(42,548,132,42,'Informar cliente\ne intervalo')
        activity_box(255,548,150,42,'Validar identidade\ne papel')
        diamond(330,480,'Autorizado e\nvínculo ativo?')
        activity_box(240,400,180,45,'Validar disponibilidade\ne conflitos')
        diamond(330,332,'Intervalo\nlivre?')
        activity_box(260,260,140,42,'Persistir\nagendamento')
        d.add(Rect(238,210,190,7,fillColor=INK,strokeColor=INK))
        activity_box(475,142,132,42,'Registrar auditoria')
        activity_box(475,78,132,42,'Solicitar aviso')
        d.add(Rect(238,62,190,7,fillColor=INK,strokeColor=INK))
        d.add(Ellipse(332,42,10,10,fillColor=WHITE,strokeColor=INK,strokeWidth=1.2))
        d.add(Circle(332,42,6,fillColor=INK,strokeColor=INK))
        activity_box(25,425,150,40,'Recusar e informar')
        activity_box(25,302,150,40,'Informar conflito')
        flow(108,603,108,590); flow(174,569,255,569); flow(330,548,330,504)
        flow(330,456,330,445,'sim',340,448); flow(273,480,175,445,'não',210,460)
        flow(330,400,330,356); flow(330,308,330,302,'sim',340,310)
        flow(273,332,175,322,'não',210,338); flow(330,260,330,217)
        flow(428,213,475,163); flow(428,213,475,99)
        flow(541,142,428,66); flow(541,78,428,66); flow(332,62,332,52)
        flow(100,425,100,42); flow(100,302,100,42)
        d.scale(.64,.64); d.width=410; d.height=460; return d
    elif kind=='state':
        states=[(25,170,'CRIADA'),(165,170,'ENVIADA'),(305,170,'OFERTADA'),(445,170,'ACEITA'),(585,170,'CONVERTIDA')]
        for x,y,n in states:
            d.add(Rect(x,y,115,48,rx=0,ry=0,fillColor=TEAL,strokeColor=BLUE)); d.add(String(x+10,y+13,n,fontName='TimesDossie-Bold',fontSize=21,fillColor=INK))
        for i in range(4): edge(d,states[i][0]+115,194,states[i+1][0],194,'')
        for x,label in [(130,'criar'),(270,'enviar'),(410,'aceitar'),(552,'converter')]:
            d.add(String(x,230,label,fontName='TimesDossie',fontSize=13,fillColor=INK))
        box(d,120,60,135,45,'EXPIRADA',(),fill=PALE); box(d,325,60,135,45,'RECUSADA',(),fill=PALE); box(d,530,60,135,45,'CANCELADA',(),fill=PALE)
        edge(d,365,170,190,105,''); edge(d,365,170,392,105,''); edge(d,220,170,597,105,'')
        for x,label in [(140,'prazo'),(350,'recusa'),(475,'vaga retirada')]:
            d.add(String(x,122,label,fontName='TimesDossie',fontSize=13,fillColor=INK))
    elif kind=='packages':
        box(d,55,265,175,75,'apresentacao',['interfaces e controladores'],fill=PALE)
        box(d,300,265,190,75,'aplicacao',['casos de uso e orquestração'],fill=TEAL)
        box(d,555,265,180,75,'dominio',['entidades e regras'],fill=TEAL)
        box(d,300,95,190,75,'infraestrutura',['persistência, notificações, auditoria'],fill=PALE)
        edge(d,230,300,300,300,'usa'); edge(d,490,300,555,300,'consulta'); edge(d,490,155,395,265,'implementa portas')
    elif kind=='components':
        nodes=[(35,245,'Portal Web'),(205,245,'API / Fachada'),(385,245,'Identidade e Acesso'),(565,245,'Domínio Agenda'),(205,85,'Persistência SQL'),(425,85,'Auditoria'),(610,85,'Adaptador de aviso')]
        for x,y,n in nodes: box(d,x,y,145,60,n,('interface explícita',),fill=TEAL)
        for a,b,l in [((180,275),(205,275),'HTTPS'),((350,275),(385,275),'IAuth'),((530,275),(565,275),'IAgenda'),((280,245),(280,145),'IRepositorio'),((455,245),(470,145),'IAuditoria'),((565,250),(610,145),'IEvento')]: edge(d,*a,*b,l)
    elif kind=='deployment':
        box(d,35,230,205,95,'Dispositivo do usuário',['Navegador','HTTPS'],fill=PALE)
        box(d,295,205,220,140,'Ambiente da aplicação',['Portal/API','Serviços de domínio','Autorização e auditoria'],fill=TEAL)
        box(d,570,230,185,95,'Servidor de dados',['SQL relacional','backup protegido'],fill=PALE)
        box(d,345,50,210,80,'Serviço externo',['Gateway de notificação','canal autenticado'],fill=PALE)
        edge(d,240,275,295,275,'TLS'); edge(d,515,275,570,275,'canal privado'); edge(d,405,205,445,130,'HTTPS/API')
    elif kind=='erd':
        specs=[(15,290,'USUARIO',['PK usuario_id','email UQ; hash; status']), (185,290,'USUARIO_PAPEL',['PK/FK usuario_id','PK/FK papel_id']), (355,290,'PAPEL',['PK papel_id; codigo UQ']), (525,290,'PAPEL_PERMISSAO',['PK/FK papel_id','PK/FK permissao_id']),
               (15,200,'PSICOLOGO',['PK/FK usuario_id','registro UQ*']), (185,200,'PSICOLOGO_AREA',['PK/FK usuario_id','PK/FK area_id']), (355,200,'AREA_ATUACAO',['PK area_id','nome UQ']), (525,200,'PERMISSAO',['PK permissao_id','codigo UQ']),
               (15,110,'VINCULO',['PK vinculo_id','FK psicologo, cliente','inicio, fim, status']), (185,110,'CLIENTE',['PK cliente_id','nome, status']), (355,110,'DISPONIBILIDADE',['PK disponibilidade_id','FK psicologo; início/fim']), (525,110,'AGENDAMENTO',['PK agendamento_id','FK psicologo/cliente','início/fim/status']),
                (15,20,'AUDITORIA',['PK auditoria_id','FK ator; ação/alvo']), (185,20,'LISTA_ESPERA',['PK entrada_id','FK cliente; estado']), (355,20,'ATENDIMENTO',['PK atendimento_id','FK agendamento UQ']), (525,20,'OFERTA_HORARIO',['PK oferta_id','FK entrada, psicólogo','intervalo, token hash, expira'])]
        for x,y,n,ls in specs: box(d,x,y,145,65,n,ls)
        for a,b,l in [((160,322),(185,322),'1:N'),((330,322),(355,322),'N:1'),((500,322),(525,322),'1:N'),((597,290),(597,265),'N:1'),
                      ((87,290),(87,265),'1:0..1'),((160,232),(185,232),'1:N'),((330,232),(355,232),'N:1'),((87,200),(87,175),'1:N'),
                      ((160,142),(185,142),'N:1'),((87,200),(87,175),'1:N'),((160,142),(185,142),'N:1'),((330,142),(355,142),'1:N'),
                      ((500,142),(525,142),'1:N'),((597,110),(427,65),'1:0..1'),((257,110),(257,65),'1:N'),((87,110),(87,65),'1:N'),((330,52),(525,52),'aceita'),((612,200),(597,85),'psicólogo')]: edge(d,*a,*b,l)
    if kind.startswith('seq'):
        d.scale(.68,.68); d.width=435; d.height=367
    else:
        d.scale(.58,.58); d.width=458; d.height=226
    return d

def make_pdf(filename, title, subtitle, sections, diag=None, landscape_page=False):
    pagesize=landscape(A4) if landscape_page else A4
    path=OUT/filename
    doc=SimpleDocTemplate(str(path),pagesize=pagesize,rightMargin=20*mm,leftMargin=30*mm,
                          topMargin=30*mm,bottomMargin=20*mm,title=title,author='Grupo AV3 · PPI')
    if diag:
        # Give diagram sheets the same editorial header, title hierarchy and
        # 20 mm page inset as the rest of the dossier. Center the figure in
        # the usable landscape area instead of letting it float at the top.
        from reportlab.platypus import Table as LayoutTable, TableStyle as LayoutTableStyle
        diagram_pages=diag if isinstance(diag,list) else [diag]
        view_titles={
            '10-diagrama-classes.pdf':['Visão 1 — Identidade e papéis','Visão 2 — Perfis, vínculos e auditoria','Visão 3 — Agenda e atendimento','Visão 4 — Lista de espera e oferta'],
            '21-der-logico.pdf':['Visão 1 — Usuários e autorização','Visão 2 — Perfis e vínculos','Visão 3 — Agenda e atendimento','Visão 4 — Lista e conversão de oferta','Visão 5 — Auditoria'],
        }.get(filename,[])
        story=[Spacer(1,2*mm),para('AV3 · DOSSIÊ DE MODELAGEM','SmallX'),para(escape(title),'CoverTitle'),para(escape(subtitle),'SubTitleX'),Spacer(1,4*mm)]
        for index, figure in enumerate(diagram_pages):
            if index:
                story.append(PageBreak())
                story += [Spacer(1,2*mm),para('AV3 · DOSSIÊ DE MODELAGEM','SmallX'),para(escape(title),'CoverTitle'),para(escape(subtitle),'SubTitleX'),Spacer(1,2*mm)]
            if index < len(view_titles):
                story.append(para(escape(view_titles[index]),'H2X'))
            story.append(figure)
        story.append(PageBreak())
    else:
        story=[Spacer(1,5*mm),para('AV3 · DOSSIÊ DE MODELAGEM','SmallX'),para(escape(title),'CoverTitle'),para(escape(subtitle),'SubTitleX'),Spacer(1,4*mm)]
    for heading, content in sections:
        story.append(para(escape(heading.upper()),'H1X'))
        if isinstance(content,list):
            for item in content:
                if isinstance(item,tuple) and item and item[0]=='table': story += [table(item[1]),Spacer(1,3*mm)]
                elif isinstance(item,tuple) and item and item[0]=='bullet': story.append(para('• '+item[1]))
                else: story.append(para(item))
        else: story.append(para(content))
    doc.build(story,onFirstPage=on_page,onLaterPages=on_page)
    return path

def D(h, rows): return ('table', [h]+rows)

DOCS=[]
def add(name,title,subtitle,sections,kind=None,plant=None):

    diag=diagram(kind) if kind else None
    # Every artifact uses the same A4 portrait page, including diagram sheets.
    path=make_pdf(name,title,subtitle,sections,diag,False)
    DOCS.append(path)
    if plant:
        if name=='10-diagrama-classes.pdf':
            plant=plant.replace('class EntradaListaEspera { -preferencia: Intervalo; -status: EstadoOferta; +ofertar(vaga): void; +confirmar(): void }',
                                'class EntradaListaEspera { -preferencia: Intervalo; -status: EstadoListaEspera }\nclass OfertaHorario { -inicioOferta: DateTime; -fimOferta: DateTime; -status: EstadoOferta; -hashToken: String; -expiraEm: DateTime; +aceitar(token): void; +recusar(): void; +expirar(): void }')
            plant=plant.replace('Cliente "1" -- "0..*" EntradaListaEspera\n', 'Cliente "1" -- "0..*" EntradaListaEspera\nEntradaListaEspera "1" -- "0..*" OfertaHorario\nPerfilPsicologo "1" -- "0..*" OfertaHorario\nOfertaHorario "0..1" -- "0..1" Agendamento : converte em\n')
        if name=='21-der-logico.pdf':
            extra='''entity ENTRADA_LISTA_ESPERA {
  * entrada_id : UUID <<PK>>
  * cliente_id : UUID <<FK>>
  * preferencia_inicio : datetime
  * preferencia_fim : datetime
  * status : varchar
}
entity OFERTA_HORARIO {
  * oferta_id : UUID <<PK>>
  * entrada_id : UUID <<FK>>
  * psicologo_id : UUID <<FK>>
  agendamento_id : UUID <<FK,UQ>> [0..1]
  * inicio : datetime
  * fim : datetime
  * status : varchar
  * hash_token : varchar
  * expira_em : datetime
}
CLIENTE ||--o{ ENTRADA_LISTA_ESPERA
ENTRADA_LISTA_ESPERA ||--o{ OFERTA_HORARIO
PSICOLOGO ||--o{ OFERTA_HORARIO
OFERTA_HORARIO ||--o| AGENDAMENTO'''
            plant=plant.replace('@enduml',extra+'\n@enduml')
        if name=='09-diagrama-casos-uso.pdf':
            plant='''@startuml
left to right direction
actor Administrador
actor Psicologo
actor Atendente
actor Cliente
actor Notificacao
rectangle PPI {
  usecase "Gerenciar agendamento" as Agenda
  usecase "Verificar autorização" as Autoriza
  usecase "Gerenciar lista de espera" as Espera
  usecase "Ofertar horário compatível" as Oferta
  usecase "Gerenciar contas e papéis" as Contas
  usecase "Manter perfil profissional" as Perfil
  usecase "Gerenciar disponibilidade" as Dispon
  usecase "Gerenciar vínculos" as Vinculo
  usecase "Registrar resultado mínimo" as Resultado
  usecase "Consultar auditoria" as Auditoria
  Agenda ..> Autoriza : <<include>>
  Oferta ..> Espera : <<extend>> [há vaga compatível]
  Notificacao --> Oferta
}
Administrador --> Contas
Administrador --> Vinculo
Administrador --> Auditoria
Psicologo --> Perfil
Psicologo --> Dispon
Psicologo --> Agenda
Psicologo --> Resultado
Atendente --> Espera
Cliente --> Espera
Notificacao --> Espera
@enduml'''
        if name=='16-diagrama-atividades.pdf':
            plant='''@startuml
|Solicitante|
start
:Informar cliente e intervalo;
|Aplicação / domínio|
:Validar identidade, papel e vínculo;
if (Autorizado?) then (sim)
  :Validar disponibilidade e conflitos;
  if (Intervalo livre?) then (sim)
    :Persistir agendamento;
    fork
      |Auditoria|
      :Registrar evento;
    fork again
      |Notificação|
      :Solicitar aviso;
    end fork
  else (não)
    |Solicitante|
    :Informar conflito;
  endif
else (não)
  |Solicitante|
  :Recusar e informar motivo;
endif
stop
@enduml'''
        (SRC/(Path(name).stem+'.puml')).write_text(plant,encoding='utf-8')


def add_from_source(name, kind=None, plant=None):
    title, subtitle, sections = load_document(name)
    add(name, title, subtitle, sections, kind, plant)

add_from_source('00-proposta-solucao.pdf')

add_from_source('01-visao-escopo.pdf', plant='@startuml\nactor Administrador\nactor Psicologo\nactor Atendente\nactor "Servico de notificacao" as Notify\nrectangle PPI { usecase "Acesso, cadastro, vinculo e agenda" }\nAdministrador --> PPI\nPsicologo --> PPI\nAtendente --> PPI\nPPI --> Notify\n@enduml')

add_from_source('02-glossario-atores.pdf')

add_from_source('03-requisitos.pdf')

add_from_source('04-regras-negocio.pdf')

add_from_source('05-historias-aceite.pdf')

add_from_source('06-especificacoes-casos-uso.pdf')

PLANTS={
'08-diagrama-contexto.pdf':('@startuml\nleft to right direction\nactor Administrador\nactor Psicologo\nactor Atendente\nrectangle PPI { usecase "Administrar acesso e cadastros" as A; usecase "Vinculo, agenda e lista de espera" as G; usecase "Auditoria" as U }\ncloud "Servico de notificacao" as N\nAdministrador --> A\nAdministrador --> U\nPsicologo --> G\nAtendente --> A\nPPI --> N\n@enduml','context'),
'09-diagrama-casos-uso.pdf':('@startuml\nleft to right direction\nactor Administrador\nactor Psicologo\nactor Atendente\nactor Cliente as C\nactor Notificacao as N\nrectangle PPI { (Autenticar) as U1; (Gerenciar contas e papeis) as U2; (Manter perfil) as U3; (Manter vinculo) as U4; (Gerenciar disponibilidade) as U5; (Gerenciar agendamento) as U6; (Registrar resultado minimo) as U7; (Gerenciar lista de espera) as U8; (Consultar auditoria) as U9 }\nAdministrador --> U2; Administrador --> U4; Administrador --> U9; Psicologo --> U1; Psicologo --> U3; Psicologo --> U4; Psicologo --> U5; Psicologo --> U6; Psicologo --> U7; Atendente --> U1; Atendente --> U2; Atendente --> U4; C --> U8; N --> U8\n@enduml','usecases'),
'10-diagrama-classes.pdf':('@startuml\nclass Usuario { -id: UUID; -email: String; -hashSenha: String; -status: StatusUsuario; +autenticar(credencial): ResultadoAuth; +bloquear(): void }\nclass Papel { -id: UUID; -nome: String }\nclass Permissao { -codigo: String; -descricao: String }\nclass PerfilPsicologo { -registroProfissional: String; +atualizarPerfil(): void }\nclass AreaAtuacao { -nome: String }\nclass Cliente { -id: UUID; -status: StatusCliente }\nclass VinculoProfissional { -inicio: Date; -fim: Date?; -status: EstadoVinculo; +encerrar(data): void }\nclass Disponibilidade { -inicio: DateTime; -fim: DateTime; +validarIntervalo(): bool }\nclass Agendamento { -inicio: DateTime; -fim: DateTime; -status: EstadoAgenda; +confirmar(): void; +cancelar(motivo): void }\nclass Atendimento { -resultado: ResultadoAtendimento; -inicioReal: DateTime?; -fimReal: DateTime?; +registrarConclusao(): void }\nclass EntradaListaEspera { -preferencia: Intervalo; -status: EstadoOferta; +ofertar(vaga): void; +confirmar(): void }\nclass RegistroAuditoria { -instante: DateTime; -acao: String; -alvo: String; -resultado: String }\nUsuario "1" -- "0..*" Papel : recebe\nPapel "*" -- "*" Permissao : concede\nUsuario "1" -- "0..1" PerfilPsicologo : perfil\nPerfilPsicologo "*" -- "*" AreaAtuacao : atua em\nPerfilPsicologo "1" -- "0..*" VinculoProfissional : profissional\nCliente "1" -- "0..*" VinculoProfissional : cliente\nPerfilPsicologo "1" -- "0..*" Disponibilidade\nPerfilPsicologo "1" -- "0..*" Agendamento\nCliente "1" -- "0..*" Agendamento\nAgendamento "1" -- "0..1" Atendimento\nCliente "1" -- "0..*" EntradaListaEspera\nUsuario "1" -- "0..*" RegistroAuditoria\n@enduml','classes'),
'11-diagrama-objetos.pdf':('@startuml\nobject "u1:Usuario" as U { status=ATIVO }\nobject "p1:PerfilPsicologo" as P\nobject "c1:Cliente" as C { status=ATIVO }\nobject "v1:VinculoProfissional" as V { status=ATIVO }\nobject "a1:Agendamento" as A { status=CONFIRMADO }\nobject "l1:EntradaListaEspera" as L { status=AGUARDANDO }\nU -- P\nP -- V\nC -- V\nP -- A\nC -- A\nC -- L\n@enduml','object'),
'12-sequencia-autenticacao.pdf':('@startuml\nactor Usuario\nboundary TelaLogin\ncontrol Autenticacao\ndatabase UsuarioRepo\ncontrol Auditoria\nUsuario -> TelaLogin: enviar credencial\nTelaLogin -> Autenticacao: autenticar()\nAutenticacao -> UsuarioRepo: buscarPorEmail()\nUsuarioRepo --> Autenticacao: conta e hash\nAutenticacao -> Auditoria: registrar tentativa\nalt conta ativa e credencial válida\nAutenticacao --> TelaLogin: sessão\nelse inválida/bloqueada\nAutenticacao --> TelaLogin: recusa genérica\nend\n@enduml','seq_login'),
'13-sequencia-agendamento.pdf':('@startuml\nactor Psicologo\nboundary AgendaUI\ncontrol AgendaService\ndatabase AgendamentoRepo\ncontrol Notificacao\nPsicologo -> AgendaUI: solicitar reserva\nAgendaUI -> AgendaService: validarPermissao e vínculo\nAgendaService -> AgendamentoRepo: verificar conflito\nalt horário livre\nAgendaService -> AgendamentoRepo: persistir\nAgendaService -> Notificacao: publicar aviso\nelse conflito ou acesso negado\nAgendaService --> AgendaUI: recusar\nend\n@enduml','seq_agenda'),
'14-sequencia-lista-espera.pdf':('@startuml\nactor Atendente\nactor Cliente\nboundary ListaEsperaUI\ncontrol EsperaService\ndatabase AgendamentoRepo\ncontrol Notificacao\nAtendente -> ListaEsperaUI: registrar preferência do cliente\nListaEsperaUI -> EsperaService: salvar preferência\nEsperaService -> AgendamentoRepo: buscar compatíveis\nEsperaService -> Notificacao: enviar oferta + link de uso único\nCliente -> ListaEsperaUI: abrir link e confirmar\nListaEsperaUI -> EsperaService: validar token e escopo\nEsperaService -> AgendamentoRepo: revalidar e converter atomicamente\nalt token válido e vaga livre\nEsperaService --> Cliente: agendamento confirmado; token invalidado\nelse token inválido/expirado ou vaga ocupada\nEsperaService --> Cliente: indisponível\nend\n@enduml','seq_waitlist'),
'15-diagrama-comunicacao.pdf':('@startuml\nobject Psicologo\nobject AgendaUI\nobject AgendaService\ndatabase Repositorio\nobject Auditoria\nobject Notificador\nPsicologo -> AgendaUI: 1 solicitar\nAgendaUI -> AgendaService: 2 validar\nAgendaService -> Repositorio: 3 verificar\nAgendaService -> Auditoria: 4 registrar\nAgendaService -> Notificador: 5 avisar\n@enduml','communication'),
'16-diagrama-atividades.pdf':('@startuml\nstart\n:Solicitar agendamento;\n:Verificar identidade e papel;\nif (Permissão e vínculo válidos?) then (sim)\n:Verificar disponibilidade e conflitos;\nif (Intervalo livre?) then (sim)\n:Persistir agendamento;\n:Auditar;\n:Notificar;\nelse (não)\n:Informar conflito e auditar;\nendif\nelse (não)\n:Negar e auditar;\nendif\nstop\n@enduml','activity'),
'17-maquina-estados.pdf':('@startuml\n[*] --> CRIADA\nCRIADA --> ENVIADA: preparar oferta\nENVIADA --> OFERTADA: link enviado\nOFERTADA --> ACEITA: token válido [antes da expiração]\nACEITA --> CONVERTIDA: revalidar vaga / criar agendamento\nOFERTADA --> RECUSADA: cliente recusa\nOFERTADA --> EXPIRADA: prazo\nCRIADA --> CANCELADA: vaga retirada\nOFERTADA --> CANCELADA: oferta retirada\nCONVERTIDA --> [*]\nRECUSADA --> [*]\nEXPIRADA --> [*]\nCANCELADA --> [*]\n@enduml','state'),
'18-diagrama-pacotes.pdf':('@startuml\npackage Apresentacao\npackage Aplicacao\npackage Dominio\npackage Infraestrutura\nApresentacao --> Aplicacao\nAplicacao --> Dominio\nInfraestrutura ..> Dominio : implementa portas\nAplicacao ..> Infraestrutura : usa interfaces\n@enduml','packages'),
'19-diagrama-componentes.pdf':('@startuml\ncomponent PortalWeb\ncomponent API\ncomponent IdentidadeAcesso\ncomponent AgendaDominio\ndatabase PersistenciaSQL\ncomponent Auditoria\ncomponent AdaptadorNotificacao\nPortalWeb --> API\nAPI --> IdentidadeAcesso\nAPI --> AgendaDominio\nAgendaDominio --> PersistenciaSQL\nAgendaDominio --> Auditoria\nAgendaDominio --> AdaptadorNotificacao\n@enduml','components'),
'20-diagrama-implantacao.pdf':('@startuml\nnode "Dispositivo do usuário" { artifact Navegador }\nnode "Ambiente da aplicação" { artifact PortalAPI; artifact ServicosDominio }\ndatabase "Servidor SQL" as DB\nnode "Serviço externo" { artifact GatewayNotificacao }\nNavegador --> PortalAPI : HTTPS/TLS\nServicosDominio --> DB : canal privado\nServicosDominio --> GatewayNotificacao : HTTPS\n@enduml','deployment'),
'21-der-logico.pdf':('@startuml\nentity USUARIO { * usuario_id : UUID <<PK>>; * email : varchar <<UQ>>; * hash_senha : varchar; * status : varchar }\nentity PAPEL { * papel_id : UUID <<PK>>; * nome : varchar }\nentity PERMISSAO { * permissao_id : UUID <<PK>>; * codigo : varchar <<UQ>> }\nentity USUARIO_PAPEL { * usuario_id : UUID <<PK,FK>>; * papel_id : UUID <<PK,FK>> }\nentity PSICOLOGO { * usuario_id : UUID <<PK,FK>>; * registro : varchar }\nentity CLIENTE { * cliente_id : UUID <<PK>>; * status : varchar }\nentity VINCULO { * vinculo_id : UUID <<PK>>; * psicologo_id : UUID <<FK>>; * cliente_id : UUID <<FK>>; * inicio : date; fim : date? }\nentity AGENDAMENTO { * agendamento_id : UUID <<PK>>; psicologo_id : UUID <<FK>>; cliente_id : UUID <<FK>>; inicio : datetime; fim : datetime; status : varchar }\nentity ATENDIMENTO { * atendimento_id : UUID <<PK>>; agendamento_id : UUID <<FK,UQ>>; resultado : varchar }\nUSUARIO ||--o{ USUARIO_PAPEL\nPAPEL ||--o{ USUARIO_PAPEL\nUSUARIO ||--o| PSICOLOGO\nCLIENTE ||--o{ VINCULO\nPSICOLOGO ||--o{ VINCULO\nCLIENTE ||--o{ AGENDAMENTO\nPSICOLOGO ||--o{ AGENDAMENTO\nAGENDAMENTO ||--o| ATENDIMENTO\n@enduml','erd')}

diagram_info = {filename: load_document(filename) for filename in PLANTS}

for fname,(title,subtitle,sections) in diagram_info.items():
    plant,kind=PLANTS[fname]
    add(fname,title,subtitle,sections,kind,plant)

add_from_source('22-dicionario-mapeamento.pdf')

add_from_source('23-matriz-rastreabilidade.pdf')

add_from_source('24-qualidade-normas.pdf')

add_from_source('25-processo-ciclo-vida.pdf')

add_from_source('26-relatorio-equipe-pitch.pdf')

add_from_source('27-dificuldade-e-decisoes.pdf')

print(f'Gerados {len(DOCS)} PDFs em {OUT}')
