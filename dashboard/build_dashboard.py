"""Dashboard 09. Datos FICTICIOS (planta inventada). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); par=pd.read_csv("analysis/pareto.csv"); lt=pd.read_csv("analysis/linea_turno.csv"); w=pd.read_csv("analysis/carta_p.csv")
arriba=int((w.p>w.ucl).sum())
fig,bg=new()
header(bg,"09 · Quality & Defect Control",f"Dos defectos explican el {k['pareto2']*100:.0f}% del rechazo y la Línea C de noche triplica a la mejor",
 "Planta manufacturera (ficticia) · 4 líneas, 3 turnos · 1,69 M de unidades inspeccionadas en 2025 · datos sintéticos, ver README")
kpis(bg,[("Unidades inspeccionadas","1,69 M",f"{k['defectuosas']:,} defectuosas".replace(",","."),BLUE),("Tasa de defectos",f"{k['tasa']*100:.2f}%",f"{k['ppm']:,.0f} PPM".replace(",","."),AMB),
 ("Turno de noche",f"{k['noche']*100:.1f}%",f"vs {k['manana']*100:.1f}% en el turno de mañana",RED),("Semanas fuera de control",f"{int(k['semanas_fuera'])} de {k['semanas']}",f"{arriba} sobre el límite superior (junio)",AMB)])
ax=panel(fig,bg,60,370,900,530,"Pareto de defectos por tipo","Soldadura y dimensional concentran casi dos tercios",pad=(60,86,70,70))
x=np.arange(len(par)); ax.bar(x,par.defectos/1e3,color=[RED,RED,BLUE,BLUE,BLUE],width=.6)
for i,(v,p) in enumerate(zip(par.defectos/1e3,par.pct)): ax.text(i,v+.4,f"{p*100:.0f}%",ha="center",color=TXT,fontsize=14,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(["Soldadura","Dimensional","Acabado\nsuperficial","Empaque","Otros"]); ax.tick_params(labelsize=12.5,colors=TXT); ax.set_yticks([]); ax.set_ylim(0,20)
a2=ax.twinx(); a2.plot(x,par.acum*100,color=AMB,lw=3,marker="o",ms=7); a2.set_ylim(0,110); a2.set_yticks([0,50,100]); a2.set_yticklabels(["0%","50%","100%"]); a2.tick_params(colors=MUT,length=0,labelsize=11)
for s in a2.spines.values(): s.set_visible(False)
note(a2,(1,par.acum.iloc[1]*100),(2.45,64),f"Acumulado {par.acum.iloc[1]*100:.0f}% con 2 tipos",AMB)
ax=panel(fig,bg,984,370,876,530,"Tasa de defectos por línea y turno (%)","El turno de noche es peor en las cuatro líneas; C-Noche es el punto crítico",pad=(110,100,40,40))
turnos=["Mañana","Tarde","Noche"]; lines=["Línea A","Línea B","Línea C","Línea D"]
M=np.array([[lt[(lt.linea==l)&(lt.turno==t)].tasa.iloc[0]*100 for t in turnos] for l in lines])
from matplotlib.colors import LinearSegmentedColormap
cm=LinearSegmentedColormap.from_list("q",["#1B3A57","#2B5C8A","#F5B942","#FF6B81"]); ax.imshow(M,cmap=cm,aspect="auto",vmin=1.5,vmax=5.5)
ax.set_xticks(range(3)); ax.set_xticklabels(turnos); ax.set_yticks(range(4)); ax.set_yticklabels(lines); ax.xaxis.tick_top(); ax.tick_params(labelsize=13,colors=TXT)
for i in range(4):
    for j in range(3): ax.text(j,i,f"{M[i,j]:.1f}%".replace(".",","),ha="center",va="center",color="#0B111C" if M[i,j]>3.2 else TXT,fontsize=17,fontweight="bold")
ax.set_xticks(np.arange(-.5,3,1),minor=True); ax.set_yticks(np.arange(-.5,4,1),minor=True); ax.grid(which="minor",color=BG,lw=4); ax.tick_params(which="minor",length=0)
strip(bg,"Qué haría","1) Plan de acción de soldadura y control dimensional.   2) Auditar el proceso de la Línea C en el turno de noche.   3) Revisar el lote de materia prima de junio.")
footer(bg,"Datos sintéticos (data/generate_data.py, semilla fija). Los problemas de C-Noche y del lote de junio son supuestos del generador, declarados en el README.")
fig.savefig("dashboard/quality_dashboard.png",dpi=100,facecolor=BG)
