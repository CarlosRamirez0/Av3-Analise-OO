from pathlib import Path
import os
import re
import subprocess
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether, Image)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, Circle, Ellipse
from content_loader import load_document

ROOT = Path(__file__).resolve().parents[1]
PDF_ROOT = ROOT / 'PDFs'
TOPIC_DIRS = {
    '01-proposta-solucao.pdf': '01-Proposta',
    **{f'{number:02d}-': '02-Visao-e-requisitos' for number in range(2, 8)},
    **{f'{number:02d}-': '03-Diagramas' for number in range(8, 24)},
    '24-': '04-Persistencia',
    **{f'{number:02d}-': '05-Qualidade-e-processo' for number in range(25, 28)},
    '28-': '06-Entrega',
    '30-': '06-Entrega',
    '29-': '05-Qualidade-e-processo',
}
SRC = ROOT / 'fontes' / 'diagramas'

class CroppedDiagram(Image):
    """Show an overlapping horizontal slice of a wide diagram on portrait A4."""
    def __init__(self, filename, left, right, width=440):
        from PIL import Image as PILImage
        with PILImage.open(filename) as source:
            source_width, source_height = source.size
        self.slice_left = left
        self.slice_right = right
        self.source_width = source_width
        scale = width / (source_width * (right - left))
        self.full_width = source_width * scale
        height = source_height * scale
        super().__init__(str(filename), width=width, height=height)

    def draw(self):
        canvas = self.canv
        canvas.saveState()
        canvas.rect(0, 0, self.drawWidth, self.drawHeight, stroke=0, fill=0)
        clip = canvas.beginPath()
        clip.rect(0, 0, self.drawWidth, self.drawHeight)
        canvas.clipPath(clip, stroke=0, fill=0)
        x_offset = self.slice_left * self.full_width
        canvas.drawImage(self.filename, -x_offset, 0, width=self.full_width,
                         height=self.drawHeight, preserveAspectRatio=False, mask='auto')
        canvas.restoreState()
SRC.mkdir(parents=True, exist_ok=True)
SELECTED_TOPIC = os.environ.get('DOSSIE_TOPIC')
SELECTED_PDFS = {name.strip() for name in os.environ.get('DOSSIE_ONLY', '').split(',') if name.strip()}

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
        'communication':['17-diagrama-comunicacao.dot'],
        'components':['21-diagrama-componentes.dot'],
        'deployment':['22-diagrama-implantacao.dot'],
        'erd':['23-der-logico-visao-1.dot', '23-der-logico-visao-2.dot', '23-der-logico-visao-3.dot', '23-der-logico-visao-4.dot', '23-der-logico-visao-5.dot', '23-der-logico-visao-6.dot'],
    }
    if kind in graphviz_sources:
        renderer=Path(__file__).with_name('render_graphviz.mjs')
        node=Path(r'C:\Users\MICRO\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe')
        images=[]
        for source_name in graphviz_sources[kind]:
            dot_path=SRC/source_name
            png_path=SRC/(dot_path.stem+'.png')
            if not png_path.exists() or dot_path.stat().st_mtime_ns > png_path.stat().st_mtime_ns:
                subprocess.run([str(node),str(renderer),str(dot_path),str(png_path),'dot'],check=True)
            if kind == 'deployment':
                images.extend([
                    CroppedDiagram(png_path, 0.00, 0.55),
                    CroppedDiagram(png_path, 0.28, 0.72),
                    CroppedDiagram(png_path, 0.55, 1.00),
                ])
            else:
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
        box(d,610,100,155,65,'Cliente (cargo CLIENTE)',('conta autenticada','consulta própria agenda','responde oferta por link'),fill=PALE); edge(d,500,155,610,135,'')
        d.add(String(510,178,'confirma oferta',fontName='TimesDossie',fontSize=17,fillColor=INK))
        d.add(String(510,160,'consulta próprios agendamentos',fontName='TimesDossie',fontSize=14,fillColor=INK))
    elif kind=='usecases':
        actor_cases=[
            ('Administrador', [
                ('UC-01','Autenticar usuário'),('UC-02','Gerenciar contas e cargos'),
                ('UC-03','Manter perfil profissional'),('UC-04','Cadastrar cliente'),
                ('UC-05','Manter vínculo profissional-cliente'),('UC-07','Gerenciar agendamento'),
                ('UC-09','Consultar auditoria'),('UC-11','Consultar painel geral'),
                ('UC-12','Consultar histórico mínimo')]),
            ('Psicólogo', [
                ('UC-01','Autenticar usuário'),('UC-03','Manter perfil profissional'),
                ('UC-06','Gerenciar disponibilidade'),('UC-07','Gerenciar agendamento'),
                ('UC-08','Registrar resultado mínimo'),('UC-12','Consultar histórico mínimo')]),
            ('Atendente', [
                ('UC-01','Autenticar usuário'),('UC-04','Cadastrar cliente'),
                ('UC-07','Gerenciar agendamento'),('UC-10','Registrar preferência e apoiar oferta')]),
            ('Cliente', [
                ('UC-01','Autenticar usuário'),('UC-10','Aceitar ou recusar oferta por link'),
                ('UC-13','Consultar próprios agendamentos')]),
            ('Serviço de notificação', [('UC-10','Enviar aviso da oferta')]),
        ]
        def actor(d,cx,cy,label):
            d.add(Circle(cx,cy+15,6,fillColor=WHITE,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx,cy+9,cx,cy-8,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx-9,cy+3,cx+9,cy+3,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx,cy-8,cx-7,cy-16,strokeColor=INK,strokeWidth=1.1))
            d.add(Line(cx,cy-8,cx+7,cy-16,strokeColor=INK,strokeWidth=1.1))
            d.add(String(cx-55,cy-32,label,fontName='TimesDossie',fontSize=13,fillColor=INK))
        views=[]
        for role,cases in actor_cases:
            d=Drawing(790,540)
            d.add(Rect(175,35,570,470,fillColor=WHITE,strokeColor=INK,strokeWidth=1.2))
            d.add(String(445,480,'PPI',fontName='TimesDossie-Bold',fontSize=18,fillColor=INK))
            actor(d,75,270,role)
            gap=405/max(len(cases),1)
            ys=[455-index*gap for index in range(len(cases))]
            for (_,label),y in zip(cases,ys):
                d.add(Line(132,270,340,y,strokeColor=INK,strokeWidth=.7))
            for ((code,label),y) in zip(cases,ys):
                d.add(Ellipse(470,y,130,14,fillColor=WHITE,strokeColor=INK,strokeWidth=1))
                centered_draw_text(d,340,y-15,260,30,f'{code} — {label}',font_size=16)
            note = ('Notificações apenas informam; não decidem nem alteram reservas.'
                    if role == 'Serviço de notificação'
                    else 'A autenticação é pré-condição; cada operação verifica cargo e contexto.')
            d.add(String(195,52,note,
                        fontName='TimesDossie',fontSize=12,fillColor=INK))
            d.scale(.60,.60); d.width=474; d.height=324
            views.append(d)
        return views
    elif kind=='classes':
        boxes=[(5,285,'Usuario',['id; email; hashSenha','cargo; status; autenticar()']),
               (163,285,'Cargo',['id; ADMIN/PSI/ATE/CLI']), (321,285,'Autorizacao',['cargo; contexto']),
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
        specs=[(30,230,'u1:Usuario',['cargo=PSICOLOGO','status=ATIVO']), (220,230,'p1:PerfilPsicologo',['registro=CRP-fictício']),
               (420,230,'u2:Usuario',['cargo=CLIENTE','status=ATIVO']), (610,230,'c1:Cliente',['perfil de u2']), (220,80,'v1:Vinculo',['status=ATIVO']),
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
            parts=['Ator autorizado','AgendaUI','AgendaService','AgendamentoRepo','Notificacao']
            xs=[25,150,275,400,525]
            messages=[(0,1,'solicitar ação'),(1,2,'autorizar'),(2,3,'ler status'),(3,2,'checar conflito'),(2,3,'salvar ação'),(2,4,'auditar'),(2,1,'retornar status')]
        elif kind=='seq_client_registration':
            parts=['Ator','CadastroUI','CadastroService','UsuarioRepo','ClienteRepo','Auditoria']
            xs=[10,115,220,325,430,535]
            messages=[(0,1,'dados'),(1,2,'cadastrar'),(2,3,'validar ID'),(3,2,'resultado'),(2,3,'salvar conta'),(2,4,'salvar perfil'),(2,5,'auditar'),(2,1,'concluído')]
        elif kind=='seq_account_management':
            parts=['Admin','Gestao UI','ContaService','Autorizacao','UsuarioRepo','Auditoria']
            xs=[10,115,220,325,430,535]
            messages=[(0,1,'iniciar'),(1,2,'solicitar'),(2,3,'autorizar'),(3,2,'resultado'),(2,4,'buscar/validar'),(2,4,'salvar conta/perfil'),(2,5,'auditar'),(2,1,'responder')]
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
        elif kind=='seq_agenda': alt_text='Alternativa: acesso negado, estado incompatível ou conflito → recusar e não alterar.'
        elif kind=='seq_client_registration': alt_text='Alternativa: sem autorização, duplicidade ou falha de persistência → não concluir cadastro.'
        elif kind=='seq_account_management': alt_text='Alternativa: negado, dado inválido ou falha → manter conta sem alteração e auditar resultado.'
        else: alt_text='Alternativa: token inválido/expirado, recusa ou vaga ocupada → não converter.'
        d.add(Rect(20,alt_y,600,36,fillColor=PALE,strokeColor=BLUE)); d.add(String(28,alt_y+12,alt_text,fontName='TimesDossie',fontSize=14,fillColor=INK))
    elif kind=='communication':
        points=[(90,230,'Psicólogo'),(260,300,'AgendaUI'),(430,225,'AgendaService'),(620,300,'Repositorio'),(620,100,'Auditoria'),(300,80,'Notificador')]
        for x,y,n in points: box(d,x,y,115,46,n,(),fill=TEAL)
        for (a,b,l) in [((205,253),(260,323),'1 solicitar'),((375,323),(430,248),'2 validar'),((545,248),(620,323),'3 consultar conflito'),((485,225),(620,146),'4 registrar resultado'),((430,225),(415,126),'5 publicar evento')]: edge(d,*a,*b,l)
    elif kind=='activity':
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
        appointment=Drawing(790,390)
        appointment.add(Circle(180,310,7,fillColor=INK,strokeColor=INK))
        box(appointment,205,285,150,50,'AGENDADO',(),fill=TEAL)
        box(appointment,435,285,150,50,'CONFIRMADO',(),fill=TEAL)
        box(appointment,105,85,150,50,'CANCELADO',(),fill=PALE)
        box(appointment,535,85,150,50,'REMARCADO',(),fill=PALE)
        edge(appointment,187,310,205,310,'')
        edge(appointment,355,310,435,310,'')
        appointment.add(String(375,322,'confirmar',fontName='TimesDossie',fontSize=14,fillColor=INK))
        # Cancelar e remarcar têm rotas próprias para não cruzar nem cobrir os estados.
        for a,b in [((260,285),(245,260)),((245,260),(80,260)),((80,260),(80,110)),((80,110),(105,110))]:
            appointment.add(Line(a[0],a[1],b[0],b[1],strokeColor=INK,strokeWidth=.8))
        edge(appointment,80,110,105,110,'')
        appointment.add(String(87,190,'cancelar',fontName='TimesDossie',fontSize=14,fillColor=INK))
        for a,b in [((320,335),(320,365)),((320,365),(710,365)),((710,365),(710,110)),((710,110),(685,110))]:
            appointment.add(Line(a[0],a[1],b[0],b[1],strokeColor=INK,strokeWidth=.8))
        edge(appointment,710,110,685,110,'')
        appointment.add(String(600,373,'remarcar',fontName='TimesDossie',fontSize=14,fillColor=INK))
        # Route the cancellation from CONFIRMADO around the lower edge and
        # terminate it on CANCELADO's right border.
        for a,b in [((475,285),(475,160)),((475,160),(255,160)),((255,160),(255,110))]:
            appointment.add(Line(a[0],a[1],b[0],b[1],strokeColor=INK,strokeWidth=.8))
        edge(appointment,255,160,255,110,'')
        appointment.add(String(390,202,'cancelar',fontName='TimesDossie',fontSize=14,fillColor=INK))
        edge(appointment,535,285,610,135,'')
        appointment.add(String(555,202,'remarcar',fontName='TimesDossie',fontSize=14,fillColor=INK))
        appointment.add(String(70,35,'Remarcar encerra o original e cria outro registro ligado a ele.',fontName='TimesDossie',fontSize=13,fillColor=INK))
        appointment.add(String(70,18,'Atendimento é separado: resultado REALIZADO ou NAO_REALIZADO.',fontName='TimesDossie',fontSize=12,fillColor=INK))
        appointment.scale(.58,.58); appointment.width=458; appointment.height=226

        offer=Drawing(560,760)
        offer.add(Circle(260,730,6,fillColor=INK,strokeColor=INK))
        offer_states=[('CRIADA',630),('ENVIADA',520),('OFERTADA',410),('ACEITA',300),('CONVERTIDA',190)]
        for name,y in offer_states:
            offer.add(Rect(155,y,210,52,rx=0,ry=0,fillColor=TEAL if name not in ('CONVERTIDA',) else PALE,strokeColor=BLUE))
            offer.add(String(168,y+18,name,fontName='TimesDossie-Bold',fontSize=18,fillColor=INK))
        edge(offer,260,724,260,682,'')
        for i in range(len(offer_states)-1):
            edge(offer,260,offer_states[i][1],260,offer_states[i+1][1]+52,'')
        transitions=[
            (282,700,'gerar hash'),
            (282,590,'enfileirar aviso'),
            (282,480,'envio aceito'),
            (282,370,'aceitar [token válido]'),
            (282,260,'converter [vaga livre]'),
        ]
        for x,y,label in transitions:
            offer.add(String(x,y,label,fontName='TimesDossie',fontSize=13,fillColor=INK))
        for name,y,label in [('EXPIRADA',432,'prazo vencido'),('RECUSADA',342,'recusa'),('CANCELADA',252,'cancelar autorizado')]:
            offer.add(Rect(405,y,145,44,rx=0,ry=0,fillColor=PALE,strokeColor=BLUE))
            offer.add(String(416,y+15,name,fontName='TimesDossie-Bold',fontSize=14,fillColor=INK))
            offer.add(String(420,y+50,label,fontName='TimesDossie',fontSize=11,fillColor=INK))
        edge(offer,365,436,405,454,'')
        edge(offer,365,436,405,364,'')
        edge(offer,365,436,405,274,'')
        offer.scale(.58,.58); offer.width=325; offer.height=441
        return [appointment,offer]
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
        specs=[(15,290,'CARGO',['PK cargo_id','nome UQ; quatro valores fixos']), (185,290,'USUARIO',['PK usuario_id','FK cargo_id NOT NULL','email UQ; hash; status']), (355,290,'PSICOLOGO',['PK/FK usuario_id','registro UQ*']), (525,290,'PSICOLOGO_AREA',['PK/FK usuario_id','PK/FK area_id']),
               (15,200,'AREA_ATUACAO',['PK area_id','nome UQ']), (185,200,'VINCULO',['PK vinculo_id','FK psicologo, cliente','inicio, fim, status']), (355,200,'CLIENTE',['PK cliente_id','nome, status']), (525,200,'DISPONIBILIDADE',['PK disponibilidade_id','FK psicologo; início/fim']),
               (15,110,'AGENDAMENTO',['PK agendamento_id','FK psicologo/cliente','início/fim/status']), (185,110,'AUDITORIA',['PK auditoria_id','FK ator; ação/alvo']), (355,110,'LISTA_ESPERA',['PK entrada_id','FK cliente; estado']), (525,110,'ATENDIMENTO',['PK atendimento_id','FK agendamento UQ']),
                (15,20,'OFERTA_HORARIO',['PK oferta_id','FK entrada, psicólogo','intervalo, token hash, expira']), (185,20,'NOTA',['Autorização','tipo + contexto']), (355,20,'NOTA2',['Sem catálogo de','permissões persistidas']), (525,20,'NOTA3',['Vínculo e titularidade','também são verificados'])]
        for x,y,n,ls in specs: box(d,x,y,145,65,n,ls)
        for a,b,l in [((160,322),(185,322),'1:N'),((330,322),(355,322),'1:0..1'),((500,322),(525,322),'N:M'),((87,290),(87,265),'1:N'),
                      ((232,290),(232,265),'1:N'),((402,290),(402,265),'N:1'),((572,290),(572,265),'1:N'),((87,200),(87,175),'N:1'),
                      ((257,200),(257,175),'1:N'),((427,200),(427,175),'1:0..1'),((597,200),(597,175),'1:N'),((87,110),(87,85),'1:N'),((257,110),(257,85),'1:N'),((427,110),(427,85),'1:0..1')]: edge(d,*a,*b,l)
    if kind.startswith('seq'):
        d.scale(.68,.68); d.width=435; d.height=367
    else:
        d.scale(.58,.58); d.width=458; d.height=226
    return d

def make_pdf(filename, title, subtitle, sections, diag=None):
    pagesize=A4
    folder = next((value for prefix, value in TOPIC_DIRS.items() if filename.startswith(prefix)), None)
    if folder is None:
        raise ValueError(f'PDF sem pasta temática definida: {filename}')
    path=PDF_ROOT/folder/filename
    path.parent.mkdir(parents=True, exist_ok=True)
    doc=SimpleDocTemplate(str(path),pagesize=pagesize,rightMargin=20*mm,leftMargin=30*mm,
                          topMargin=30*mm,bottomMargin=20*mm,title=title,author='Grupo AV3 · PPI')
    if diag:
        # Give diagram sheets the same editorial header, title hierarchy and
        # 20 mm page inset as the rest of the dossier. Keep every sheet in
        # portrait A4; wide diagrams are split into overlapping readable views.
        from reportlab.platypus import Table as LayoutTable, TableStyle as LayoutTableStyle
        diagram_pages=diag if isinstance(diag,list) else [diag]
        view_titles={
            '09-diagrama-casos-uso.pdf':['Administrador','Psicólogo','Atendente','Cliente','Serviço de notificação'],
            '10-diagrama-classes.pdf':['Visão 1 — Identidade e papéis','Visão 2 — Perfis, vínculos e auditoria','Visão 3 — Agenda e atendimento','Visão 4 — Lista de espera e oferta'],
            '19-maquina-estados.pdf':['Ciclo de vida do agendamento','Ciclo de vida da oferta de horário'],
            '22-diagrama-implantacao.pdf':['Acesso à aplicação','Serviços e persistência','Dados e integração externa'],
            '23-der-logico.pdf':['Visão 1 — Usuários e autorização','Visão 2 — Perfis e vínculos','Visão 3 — Agenda e atendimento','Visão 4 — Lista e ofertas','Visão 5 — Conversão da oferta','Visão 6 — Auditoria'],
        }.get(filename,[])
        story=[] if filename == '22-diagrama-implantacao.pdf' else [Spacer(1,2*mm),para('AV3 · DOSSIÊ DE MODELAGEM','SmallX'),para(escape(title),'CoverTitle'),para(escape(subtitle),'SubTitleX'),Spacer(1,4*mm)]
        for index, figure in enumerate(diagram_pages):
            if index:
                story.append(PageBreak())
                if filename == '22-diagrama-implantacao.pdf':
                    story.append(Spacer(1,4*mm))
                else:
                    story += [Spacer(1,2*mm),para('AV3 · DOSSIÊ DE MODELAGEM','SmallX'),para(escape(title),'CoverTitle'),para(escape(subtitle),'SubTitleX'),Spacer(1,2*mm)]
            if index < len(view_titles):
                story.append(para(escape(view_titles[index]),'CoverTitle' if filename == '22-diagrama-implantacao.pdf' else 'H2X'))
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

def topic_for(filename):
    return next((value for prefix, value in TOPIC_DIRS.items() if filename.startswith(prefix)), None)

DOCS=[]
def add(name,title,subtitle,sections,kind=None):
    if SELECTED_TOPIC and topic_for(name) != SELECTED_TOPIC:
        return
    if SELECTED_PDFS and name not in SELECTED_PDFS:
        return
    diag=diagram(kind) if kind else None
    path=make_pdf(name,title,subtitle,sections,diag)
    DOCS.append(path)


def add_from_source(name, kind=None):
    title, subtitle, sections = load_document(name)
    add(name, title, subtitle, sections, kind)

add_from_source('01-proposta-solucao.pdf')

add_from_source('02-visao-escopo.pdf')

add_from_source('03-glossario-atores.pdf')

add_from_source('04-requisitos.pdf')

add_from_source('05-regras-negocio.pdf')

add_from_source('06-historias-aceite.pdf')

add_from_source('07-especificacoes-casos-uso.pdf')

DIAGRAM_KINDS = {'08-diagrama-contexto.pdf': 'context', '09-diagrama-casos-uso.pdf': 'usecases', '10-diagrama-classes.pdf': 'classes', '11-diagrama-objetos.pdf': 'object', '12-sequencia-autenticacao.pdf': 'seq_login', '13-sequencia-agendamento.pdf': 'seq_agenda', '14-sequencia-lista-espera.pdf': 'seq_waitlist', '15-sequencia-cadastro-cliente.pdf': 'seq_client_registration', '16-sequencia-gerenciar-contas.pdf': 'seq_account_management', '17-diagrama-comunicacao.pdf': 'communication', '18-diagrama-atividades.pdf': 'activity', '19-maquina-estados.pdf': 'state', '20-diagrama-pacotes.pdf': 'packages', '21-diagrama-componentes.pdf': 'components', '22-diagrama-implantacao.pdf': 'deployment', '23-der-logico.pdf': 'erd'}
diagram_info = {filename: load_document(filename) for filename in DIAGRAM_KINDS}

for fname,(title,subtitle,sections) in diagram_info.items():
    add(fname,title,subtitle,sections,DIAGRAM_KINDS[fname])


add_from_source('24-dicionario-mapeamento.pdf')

add_from_source('25-matriz-rastreabilidade.pdf')

add_from_source('26-qualidade-normas.pdf')

add_from_source('27-processo-ciclo-vida.pdf')

add_from_source('28-relatorio-equipe.pdf')

add_from_source('30-roteiro-video-pitch.pdf')

add_from_source('29-dificuldade-e-decisoes.pdf')

print(f'Gerados {len(DOCS)} PDFs nas respectivas pastas temáticas')
