import time
import Grafo as gr
import random

print('Creacion de grafos', time.strftime("%H:%M:%S"))



grafo=gr.Grafo()
grafo.generar_malla(5,5)
grafo.archivo_grafo('grafoMalla25')
Kruskal=grafo.Kruskal()
Kruskal.archivo_grafo('Kruskal25Malla')
KruskalInver=grafo.KruskalInverso()
KruskalInver.archivo_grafo('KruskalInver25Malla')
arbolprim=grafo.Prim()
arbolprim.archivo_grafo('Prim25Malla')

grafo2=gr.Grafo()
grafo2.generar_malla(10,10) 
grafo2.archivo_grafo('grafoMalla100')
Kruskal2=grafo2.Kruskal()
Kruskal2.archivo_grafo('Kruskal100Malla')
KruskalInver2=grafo2.KruskalInverso()
KruskalInver2.archivo_grafo('KruskalInver100Malla')
arbolprim2=grafo2.Prim()
arbolprim2.archivo_grafo('Prim100Malla')

grafo3=gr.Grafo()
grafo3.grafoSimple(50, 50)
grafo3.archivo_grafo('grafoSimple50')
Kruskal3=grafo3.Kruskal()
Kruskal3.archivo_grafo('Kruskal50Simple')
KruskalInver3=grafo3.KruskalInverso()
KruskalInver3.archivo_grafo('KruskalInver50Simple')
arbolprim3=grafo3.Prim()
arbolprim3.archivo_grafo('Prim50Simple')

grafo4=gr.Grafo()
grafo4.grafoSimple(200, 50)
grafo4.archivo_grafo('grafoSimple200')
Kruskal4=grafo4.Kruskal()
Kruskal4.archivo_grafo('Kruskal200Simple')
KruskalInver4=grafo4.KruskalInverso()
KruskalInver4.archivo_grafo('KruskalInver200Simple')
arbolprim4=grafo4.Prim()
arbolprim4.archivo_grafo('Prim200Simple')

"""


"""
grafo5=gr.Grafo()
grafo5.grafoGilbert(50, 0.1)
grafo5.archivo_grafo('grafoGilbert50')
Kruskal5=grafo5.Kruskal()
Kruskal5.archivo_grafo('Kruskal50Gilbert')
KruskalInver5=grafo5.KruskalInverso()
KruskalInver5.archivo_grafo('KruskalInver50Gilbert')
arbolprim5=grafo5.Prim()
arbolprim5.archivo_grafo('Prim50Gilbert')


grafo6=gr.Grafo()
grafo6.grafoGilbert(200, 0.01)
grafo6.archivo_grafo('grafoGilbert200')
Kruskal6=grafo6.Kruskal()
Kruskal6.archivo_grafo('Kruskal200Gilbert')
KruskalInver6=grafo6.KruskalInverso()
KruskalInver6.archivo_grafo('KruskalInver200Gilbert')
arbolprim6=grafo6.Prim()
arbolprim6.archivo_grafo('Prim200Gilbert')

"""
grafo7=gr.Grafo()
grafo7.grafoErdosReny(100, 120)
grafo7.archivo_grafo('grafoErdosReny100')
Kruskal7=grafo7.Kruskal()
Kruskal7.archivo_grafo('Kruskal100ErdosReny')
KruskalInver7=grafo7.KruskalInverso()
KruskalInver7.archivo_grafo('KruskalInver100ErdosReny')
arbolprim7=grafo7.Prim()
arbolprim7.archivo_grafo('ArbolPrim100ErdosReny')

grafo8=gr.Grafo()
grafo8.grafoErdosReny(1000, 1200)
grafo8.archivo_grafo('grafoErdosReny1000')
Kruskal8=grafo8.Kruskal()
Kruskal8.archivo_grafo('Kruskal1000ErdosReny')
KruskalInver8=grafo8.KruskalInverso()
KruskalInver8.archivo_grafo('KruskalInver1000ErdosReny')
arbolprim8=grafo8.Prim()
arbolprim8.archivo_grafo('ArbolPrim1000ErdosReny')

grafo9=gr.Grafo()
grafo9.GrafoDorogovtsevMendes(100)
grafo9.archivo_grafo('grafoDorogovtsevMendes100')
Kruskal9=grafo9.Kruskal()
Kruskal9.archivo_grafo('Kruskal100DorogovtsevMendes')
KruskalInver9=grafo9.KruskalInverso()
KruskalInver9.archivo_grafo('KruskalInver100DorogovtsevMendes')
arbolprim9=grafo9.Prim()
arbolprim9.archivo_grafo('ArbolPrim100DorogovtsevMendes')

grafo10=gr.Grafo()
grafo10.GrafoDorogovtsevMendes(1000)
grafo10.archivo_grafo('grafoDorogovtsevMendes1000')
Kruskal10=grafo10.Kruskal()
Kruskal10.archivo_grafo('Kruskal1000DorogovtsevMendes')
KruskalInver10=grafo10.KruskalInverso()
KruskalInver10.archivo_grafo('KruskalInver1000DorogovtsevMendes')
arbolprim10=grafo10.Prim()
arbolprim10.archivo_grafo('ArbolPrim1000DorogovtsevMendes')

grafo11=gr.Grafo()
grafo11.grafoBarabasiAlbert(100, 5)
grafo11.archivo_grafo('grafoBarabasiAlbert100')
Kruskal11=grafo11.Kruskal()
Kruskal11.archivo_grafo('Kruskal100BarabasiAlbert')
KruskalInver11=grafo11.KruskalInverso()
KruskalInver11.archivo_grafo('KruskalInver100BarabasiAlbert')
arbolprim11=grafo11.Prim()
arbolprim11.archivo_grafo('ArbolPrim100BarabasiAlbert')

grafo12=gr.Grafo()
grafo12.grafoBarabasiAlbert(1000, 5)
grafo12.archivo_grafo('grafoBarabasiAlbert1000')
Kruskal12=grafo12.Kruskal()
Kruskal12.archivo_grafo('Kruskal1000BarabasiAlbert')
KruskalInver12=grafo12.KruskalInverso()
KruskalInver12.archivo_grafo('KruskalInver1000BarabasiAlbert')
arbolprim12=grafo12.Prim()
arbolprim12.archivo_grafo('ArbolPrim1000BarabasiAlbert')

"""


print('termino de crear grafos ', time.strftime("%H:%M:%S"))
