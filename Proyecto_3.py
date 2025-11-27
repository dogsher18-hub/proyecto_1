import time
import Grafo as gr
import random

print('Creacion de grafos', time.strftime("%H:%M:%S"))

# --- Grafo 1: Malla (5x5) ---

# creacion del grafo
grafo=gr.Grafo()
# generacion de la malla
grafo.generar_malla(5,5)
grafo.archivo_grafo('grafoMalla25')
# seleccion aleatoria de un nodo
nodo=random.choice(grafo.obtener_nodos())
# ejecucion de dijkstra desde el nodo seleccionado
kstra,distancia=grafo.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('MallaDijkstra25',distancia) 

# --- Grafo 2: Malla (10x10) ---
grafo2=gr.Grafo()
grafo2.generar_malla(10,10) 
grafo2.archivo_grafo('grafoMalla100')
nodo=random.choice(grafo2.obtener_nodos())
kstra,distancia=grafo2.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('MallaDijkstra100',distancia)

# --- Grafo 3: Dorogovtsev-Mendes (100) ---
grafo3=gr.Grafo()
grafo3.GrafoDorogovtsevMendes(100)
grafo3.archivo_grafo('grafoDorogovtsevMendes100')
nodo=random.choice(grafo3.obtener_nodos())
kstra,distancia=grafo3.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('DorogovtsevMendesDijkstra100',distancia)

# --- Grafo 4: Dorogovtsev-Mendes (500) ---
grafo4=gr.Grafo()
grafo4.GrafoDorogovtsevMendes(500)
grafo4.archivo_grafo('grafoDorogovtsevMendes500')
nodo=random.choice(grafo4.obtener_nodos())
kstra,distancia=grafo4.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('DorogovtsevMendesDijkstra500',distancia)

# --- Grafo 5: Erdös-Rényi (100, 150) ---
grafo5=gr.Grafo()
grafo5.grafoErdosReny(100,150) # Corregido: GrafoErdosReny -> grafoErdosReny
grafo5.archivo_grafo('grafoErdosReny100')
nodo=random.choice(grafo5.obtener_nodos())
kstra,distancia=grafo5.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('ErdosRenyDijkstra100',distancia)

# --- Grafo 6: Erdös-Rényi (500, 600) ---
grafo6=gr.Grafo()
grafo6.grafoErdosReny(500,600)
grafo6.archivo_grafo('grafoErdosReny500')
nodo=random.choice(grafo6.obtener_nodos())
kstra,distancia=grafo6.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('ErdosRenyDijkstra500',distancia)

# --- Grafo 7: Gilbert (100, 0.1) ---
grafo7=gr.Grafo()
grafo7.grafoGilbert(100,0.1) # Corregido: GrafoGilbert -> grafoGilbert
grafo7.archivo_grafo('grafoGilbert100')
nodo=random.choice(grafo7.obtener_nodos())
kstra,distancia=grafo7.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('GilbertDijkstra100',distancia)

# --- Grafo 8: Gilbert (500, 0.1) ---
grafo8=gr.Grafo()
grafo8.grafoGilbert(500,0.1)
grafo8.archivo_grafo('grafoGilbert500')
nodo=random.choice(grafo8.obtener_nodos())
kstra,distancia=grafo8.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('GilbertDijkstra500',distancia)

# --- Grafo 9: Simple (100, 20) ---
grafo9=gr.Grafo()
grafo9.grafoSimple(100,20) 
grafo9.archivo_grafo('grafoSimple100')
nodo=random.choice(grafo9.obtener_nodos())
kstra,distancia=grafo9.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('SimpleDijkstra100',distancia) 
 
# --- Grafo 10: Simple (500, 100) ---
grafo10=gr.Grafo()
grafo10.grafoSimple(500,100)
grafo10.archivo_grafo('grafoSimple500')
nodo=random.choice(grafo10.obtener_nodos())
kstra,distancia=grafo10.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('SimpleDijkstra500',distancia)

# --- Grafo 11: Barabási-Albert (100, 7) ---
grafo11=gr.Grafo()
grafo11.grafoBarabasiAlbert(100,7)
grafo11.archivo_grafo('grafoBarabasiAlbert100')
nodo=random.choice(grafo11.obtener_nodos())
kstra,distancia=grafo11.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('BarabasiAlbertDijkstra100',distancia)

# --- Grafo 12: Barabási-Albert (500, 7) ---
grafo12=gr.Grafo()
grafo12.grafoBarabasiAlbert(500,7)
grafo12.archivo_grafo('grafoBarabasiAlbert500')
nodo=random.choice(grafo12.obtener_nodos())
kstra,distancia=grafo12.Dijkstra(inicio=nodo.obtener_valor())
kstra.archivo_grafo('BarabasiAlbertDijkstra500',distancia)                      


print('termino de crear grafos ', time.strftime("%H:%M:%S"))