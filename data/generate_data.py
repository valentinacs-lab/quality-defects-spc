"""Datos SINTÉTICOS de inspección de calidad de una planta ficticia (4 líneas, 3 turnos). Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(909); rows=[]
dias=pd.date_range("2025-01-01","2025-12-31",freq="D"); dias=dias[dias.dayofweek<6]
base={"Línea A":.021,"Línea B":.024,"Línea C":.026,"Línea D":.019}; turno_f={"Mañana":.85,"Tarde":1.0,"Noche":1.45}
tipos=["Soldadura","Dimensional","Acabado superficial","Empaque","Otros"]; pt=np.array([.34,.30,.18,.10,.08])
for d in dias:
    for l,b in base.items():
        for t,f in turno_f.items():
            n=int(rng.integers(380,520)); p=b*f
            if l=="Línea C" and t=="Noche": p*=1.45                      # supuesto: problema de proceso en C-Noche
            if l=="Línea B" and "2025-06-01"<=str(d.date())<="2025-06-21": p*=2.0   # supuesto: lote de materia prima defectuoso
            p=min(p,.5); k=int(rng.binomial(n,p)); mix=rng.multinomial(k,pt)
            rows.append((d.date(),l,t,n,k,*mix))
pd.DataFrame(rows,columns=["fecha","linea","turno","inspeccionadas","defectuosas"]+tipos).to_csv("data/inspecciones.csv",index=False)
