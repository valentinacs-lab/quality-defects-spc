"""Calidad: Pareto de defectos, tasa por línea/turno y carta de control p. Verificación pandas == SQL (datos sintéticos)."""
import pandas as pd, numpy as np, json, sqlite3
d=pd.read_csv("data/inspecciones.csv",parse_dates=["fecha"]); T=["Soldadura","Dimensional","Acabado superficial","Empaque","Otros"]
tot=d[T].sum().sort_values(ascending=False); par=pd.DataFrame({"tipo":tot.index,"defectos":tot.values}); par["pct"]=par.defectos/par.defectos.sum(); par["acum"]=par.pct.cumsum()
lt=d.groupby(["linea","turno"]).agg(n=("inspeccionadas","sum"),k=("defectuosas","sum")).reset_index(); lt["tasa"]=lt.k/lt.n
ln=d.groupby("linea").agg(n=("inspeccionadas","sum"),k=("defectuosas","sum")).reset_index(); ln["tasa"]=ln.k/ln.n
d["sem"]=d.fecha.dt.to_period("W").apply(lambda p:p.start_time); w=d.groupby("sem").agg(n=("inspeccionadas","sum"),k=("defectuosas","sum")).reset_index(); w["p"]=w.k/w.n
pbar=w.k.sum()/w.n.sum(); w["lcl"]=(pbar-3*np.sqrt(pbar*(1-pbar)/w.n)).clip(lower=0); w["ucl"]=pbar+3*np.sqrt(pbar*(1-pbar)/w.n); w["fuera"]=(w.p>w.ucl)|(w.p<w.lcl)
k=dict(inspeccionadas=int(d.inspeccionadas.sum()),defectuosas=int(d.defectuosas.sum()),tasa=float(pbar),ppm=float(pbar*1e6),pareto2=float(par.acum.iloc[1]),
 semanas_fuera=int(w.fuera.sum()),semanas=len(w),pbar=float(pbar),
 peor=lt.sort_values("tasa").iloc[-1][["linea","turno"]].tolist(),peor_tasa=float(lt.tasa.max()),mejor_tasa=float(lt.tasa.min()),
 noche=float(d[d.turno=="Noche"].defectuosas.sum()/d[d.turno=="Noche"].inspeccionadas.sum()),manana=float(d[d.turno=="Mañana"].defectuosas.sum()/d[d.turno=="Mañana"].inspeccionadas.sum()))
con=sqlite3.connect(":memory:"); d.drop(columns=["sem"]).assign(fecha=d.fecha.astype(str)).to_sql("i",con,index=False)
q=pd.read_sql("select linea,sum(inspeccionadas) n,sum(defectuosas) k from i group by linea order by linea",con); assert (q.n.values==ln.n.values).all() and (q.k.values==ln.k.values).all(); print("SQL == pandas OK")
par.to_csv("analysis/pareto.csv",index=False); lt.to_csv("analysis/linea_turno.csv",index=False); w.to_csv("analysis/carta_p.csv",index=False); json.dump(k,open("analysis/kpis.json","w"),indent=1)
print(k); print(par.round(3)); print(lt.round(4)); print(w[w.fuera][["sem","p","ucl"]].round(4))
