"""Genera el diagrama de arquitectura de D'tailing Auto (PNG 1920x1080).
Uso:  python generar_arquitectura.py logo.jpeg arquitectura-presentacion.png
Requiere: matplotlib, pillow.  Cambien los textos de la sección CONFIG y vuelvan a correrlo."""
import sys, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Rectangle, Polygon
from PIL import Image, ImageDraw

# ===================== CONFIG (editen aquí) =====================
BACKEND_TECH = "Python: versión por confirmar"   # ej. "Python 3.12"
DB_TECH      = "versión por confirmar"      # ej. "PostgreSQL 17" (ver Render > Info)
LOCAL_DEV    = "pgAdmin 4 · localhost:5050"
LANDING_URL  = "ramsessalinas333.github.io/base-de-datow-web"
# ================================================================
logo = sys.argv[1] if len(sys.argv) > 1 else 'logo.jpeg'
out  = sys.argv[2] if len(sys.argv) > 2 else 'arquitectura-presentacion.png'

NAVY='#2a3e52'; PANEL='#35506a'; DEEP='#22323f'; WHITE='#ffffff'; ICE='#9cc3e6'; MUTED='#c4d3e0'; INK='#2a3e52'; AMBER='#f2c14e'
plt.rcParams['font.family']=['Inter','DM Sans','DejaVu Sans']
W,H=1920,1080
fig=plt.figure(figsize=(W/100,H/100),dpi=100,facecolor=NAVY)
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(H,0); ax.axis('off')
R=fig.canvas.get_renderer()
def T(x,y,s,size=20,color=WHITE,weight='normal',ha='left',va='center',z=10,style='normal'):
    return ax.text(x,y,s,fontsize=size*0.72,color=color,fontweight=weight,ha=ha,va=va,zorder=z,style=style)
def tw(s,size,weight='normal'):
    t=ax.text(0,0,s,fontsize=size*0.72,fontweight=weight); w=t.get_window_extent(R).width; t.remove(); return w
def rbox(x0,y0,x1,y1,fc,ec='none',lw=0,r=22,z=3,ls='-',alpha=1):
    ax.add_patch(FancyBboxPatch((x0,y0),x1-x0,y1-y0,boxstyle=f'round,pad=0,rounding_size={r}',fc=fc,ec=ec,lw=lw,ls=ls,zorder=z,alpha=alpha))
def chip(x,y,s,fc=PANEL,tc=WHITE,ec='none',size=15,ls='-',h=30):
    w=tw(s,size)+28; rbox(x,y-h/2,x+w,y+h/2,fc,ec,1.6,r=h/2,z=6,ls=ls); T(x+14,y,s,size,tc,z=11); return w
def line(pts,color=ICE,lw=3.4,z=5,ls='-'):
    for a,b in zip(pts[:-2],pts[1:-1]): ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=lw,zorder=z,ls=ls,solid_capstyle='round')
    ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>',lw=lw,color=color,mutation_scale=26,shrinkA=0,shrinkB=0),zorder=z+1)
def label(x,y,s):
    w=tw(s,15,'bold')+26; rbox(x-w/2,y-16,x+w/2,y+16,DEEP,ICE,1.4,r=16,z=8); T(x,y,s,15,ICE,'bold','center',z=12)

# ---- iconos (se dibujan en azul marino sobre tarjeta blanca) ----
def ic_browser(cx,cy):
    rbox(cx-46,cy-32,cx+46,cy+32,'white',INK,3,r=8,z=8); ax.plot([cx-46,cx+46],[cy-14,cy-14],color=INK,lw=3,zorder=9)
    for i in range(3): ax.add_patch(Circle((cx-34+i*12,cy-23),3.2,fc=INK,zorder=9))
    ax.add_patch(Rectangle((cx-34,cy-4),68,8,fc=ICE,ec='none',zorder=9)); ax.add_patch(Rectangle((cx-34,cy+12),44,8,fc=ICE,ec='none',zorder=9))
def ic_page(cx,cy):
    ax.add_patch(Polygon([(cx-30,cy-40),(cx+12,cy-40),(cx+30,cy-22),(cx+30,cy+40),(cx-30,cy+40)],fc='white',ec=INK,lw=3,zorder=8,joinstyle='round'))
    ax.add_patch(Polygon([(cx+12,cy-40),(cx+12,cy-22),(cx+30,cy-22)],fc=ICE,ec=INK,lw=2.5,zorder=9))
    T(cx,cy+8,'</>',26,INK,'bold','center',z=10)
def ic_server(cx,cy):
    for k,yy in enumerate((cy-30,cy+6)):
        rbox(cx-42,yy-4,cx+42,yy+26,'white',INK,3,r=7,z=8)
        ax.add_patch(Circle((cx-28,yy+11),4,fc=ICE if k==0 else INK,zorder=9)); ax.add_patch(Circle((cx-14,yy+11),4,fc=INK,zorder=9))
        ax.plot([cx+6,cx+30],[yy+11,yy+11],color=INK,lw=3,zorder=9)
def ic_db(cx,cy):
    ax.add_patch(Rectangle((cx-38,cy-26),76,58,fc='white',ec='none',zorder=8))
    ax.plot([cx-38,cx-38],[cy-26,cy+32],color=INK,lw=3,zorder=9); ax.plot([cx+38,cx+38],[cy-26,cy+32],color=INK,lw=3,zorder=9)
    ax.add_patch(Ellipse((cx,cy+32),76,24,fc='white',ec=INK,lw=3,zorder=8)); ax.add_patch(Rectangle((cx-37,cy-26),74,58,fc='white',ec='none',zorder=8.5))
    ax.plot([cx-38,cx-38],[cy-26,cy+32],color=INK,lw=3,zorder=9); ax.plot([cx+38,cx+38],[cy-26,cy+32],color=INK,lw=3,zorder=9)
    ax.add_patch(Ellipse((cx,cy+10),76,24,fc='none',ec=INK,lw=2.5,zorder=9,alpha=.55,clip_on=True))
    ax.add_patch(Ellipse((cx,cy-26),76,24,fc=ICE,ec=INK,lw=3,zorder=10))

def card(x0,y0,x1,y1,title,sub,icon,chips,amber=None):
    rbox(x0+7,y0+9,x1+7,y1+9,DEEP,r=26,z=2,alpha=.55)          # sombra
    rbox(x0,y0,x1,y1,WHITE,r=26,z=3)
    rbox(x0,y0,x1,y0+10,ICE,r=5,z=4)
    icon((x0+x1)/2,y0+78)
    T((x0+x1)/2,y0+146,title,27,INK,'bold','center',z=11); T((x0+x1)/2,y0+178,sub,17,'#5b6b7a','','center',z=11) if False else T((x0+x1)/2,y0+178,sub,17,'#5b6b7a',ha='center',z=11)
    cx=x0+30; cy=y1-34
    for s in chips: cx+=chip(cx,cy,s,fc='#e4edf5',tc=INK,size=15)+10
    if amber: chip(cx,cy,amber,fc='none',tc='#9a6b00',ec=AMBER,size=14,ls='--')

# ---- encabezado ----
ax.add_patch(Circle((112,102),70,fc='white',zorder=4))
im=Image.open(logo).convert('RGB'); s=min(im.size); im=im.crop(((im.size[0]-s)//2,(im.size[1]-s)//2,(im.size[0]+s)//2,(im.size[1]+s)//2)).resize((560,560))
m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((6,6,553,553),fill=255); im.putalpha(m)
ax.imshow(im,extent=(42,182,172,32),zorder=5); ax.set_xlim(0,W); ax.set_ylim(H,0)
T(220,84,"Arquitectura de despliegue",46,WHITE,'bold'); T(222,134,"D'TAILING AUTO  ·  Navegador  →  Sitio web  →  Backend / API  →  Base de datos",23,ICE)
ax.plot([220,1840],[170,170],color=PANEL,lw=2,zorder=3)

# ---- tarjetas principales ----
card(70,330,470,590,"Usuario / Navegador","Clientes y personal del taller",ic_browser,["Internet","HTTPS"])
card(700,205,1100,485,"Landing page","GitHub Pages · sitio estático",ic_page,["Proyecto","Diagramas"])
T(900,409,LANDING_URL,14,"#5b6b7a",ha="center",z=12)
card(700,520,1100,780,"Servicio web","Render · FastAPI (Docker)",ic_server,["FastAPI"],amber=BACKEND_TECH)
card(1370,520,1770,780,"Base de datos","PostgreSQL · dtailing_bd",ic_db,["PostgreSQL"],amber=DB_TECH)
# flechas
line([(470,420),(585,420),(585,335),(700,335)]); label(585,378,"HTTPS")
line([(470,500),(585,500),(585,650),(700,650)]); label(585,575,"HTTPS · envío del formulario")
line([(1100,650),(1370,650)]); label(1235,610,"TCP / SQL")
line([(1370,700),(1100,700)],color=MUTED,lw=2.4); T(1235,728,"respuesta",15,MUTED,ha='center')
# desarrollo local
rbox(70,640,470,700,'none',ICE,2,r=30,z=3,ls='--'); T(270,670,LOCAL_DEV,19,ICE,'bold','center')
line([(270,700),(270,805),(1570,805),(1570,780)],color=ICE,lw=2.4,ls='--'); label(900,805,"SQL · administración")

# ---- recorrido ----
T(70,830,"Recorrido de un registro de prueba",27,WHITE,'bold')
steps=[("1","Abre la landing page","El navegador carga el sitio publicado en GitHub Pages."),
       ("2","Envía la solicitud","El formulario envía los datos por HTTPS a la API en Render."),
       ("3","Valida y guarda","FastAPI valida los datos y los inserta en PostgreSQL."),
       ("4","Comprueba","Un SELECT por la misma clave confirma que el registro se guardó.")]
for i,(n,ti,tx) in enumerate(steps):
    x0=70+i*445; rbox(x0,860,x0+405,1030,PANEL,r=24,z=3)
    ax.add_patch(Circle((x0+46,908),24,fc=WHITE,zorder=6)); T(x0+46,908,n,26,INK,'bold','center',z=11)
    T(x0+86,908,ti,23,WHITE,'bold')
    words=tx.split(); ln=[]; cur=''
    for w in words:
        if tw((cur+' '+w).strip(),18)>365: ln.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    ln.append(cur)
    for j,l in enumerate(ln): T(x0+30,960+j*29,l,18,MUTED)
    if i<3: line([(x0+410,945),(x0+440,945)],lw=3)
fig.savefig(out,dpi=100,facecolor=NAVY)
print('listo ->',out)
