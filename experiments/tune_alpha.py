from structure import instance
from algorithms import grasp
import random

ALPHAS = [-1,0.1, 0.3, 0.5, 0.7, 0.9] #Hemos añadido 0.6 pq los mejores alphas para la muestra son 0.5,0.7
instancias=["instances/MDG-a_2_n500_m50.txt","instances/MDG-a_19_n500_m50.txt","instances/MDG-a_9_n500_m50.txt","instances/MDG-a_4_100_m10.txt","instances/MDG-a_12_100_m10.txt","instances/MDG-a_20_100_m10.txt"]
desv = {a: [] for a in ALPHAS}

  # alpha -> valor
for path in instancias:
    resultados = {} 
    inst = instance.readInstance(path)
    for alpha in ALPHAS:
        random.seed(1)
        sol=grasp.execute(inst,10,alpha)
        resultados[alpha]={
            "of":sol['of'],
            "it":sol['sol']
        }
    mejor=max(resultados[alpha]["of"] for alpha in ALPHAS)
    for alpha in ALPHAS: 
        desv[alpha].append((mejor-resultados[alpha]["of"])/mejor)

media={a:sum(desv[a])/len(desv[a]) for a in ALPHAS}
mejor_alpha = min(media, key=media.get) 
print(f"Mejor alpha: {mejor_alpha} con desviación media {100*media[mejor_alpha]:.3f} %")


