import Arista as ari
import Nodo as nod
from collections import deque
import random  
import math



class Grafo:


    #inicializador de la clase Grafo
    def __init__(self, dirigido=False):
        """
        Inicializa un grafo vacio.

        -dirigido: Booleano que indica si el grafo es dirigido (por defecto False).
        """
        #Diccionario de nodos {valor: nodo}
        self.nodos = {}
        #Lista de aristas
        self.aristas = []
        self.dirigido = dirigido


    #Agregar un nodo al grafo
    def agregar_nodo(self, valor):
        """
        Agrega un nuevo nodo al grafo.
        
        -valor: Valor del nodo a agregar
        -tipo_de_dato:  Nodo.
        -retorna:       El nodo agregado.
        """
        #Verifica si el nodo ya existe
        if valor not in self.nodos:
            #Crea y agrega el nuevo nodo
            self.nodos[valor] = nod.Nodo(valor)
        #Devuelve el nodo existente o recién creado
        return self.nodos[valor]


    #Agregar una arista al grafo
    def agregar_arista(self, origen, destino):
        """
        Agrega una arista entre dos nodos.
        
        -origen: Valor del nodo origen
        -destino: Valor del nodo destino
        -tipo_de_dato:  Arista.
        -retorna:       La arista creada.
        """
        #Se verifica que ambos nodos existan en el grafo, o los crea
        nodo_origen = self.agregar_nodo(origen)
        nodo_destino = self.agregar_nodo(destino)
        
        #Se crea la arista y se agrega a la lista
        arista = ari.Arista(nodo_origen, nodo_destino, self.dirigido)
        self.aristas.append(arista)
        
        #Se actualizan los nodos vecinos
        nodo_origen.agregar_vecino(nodo_destino)
        # Si el grafo no es dirigido, se agrega la conexion inversa
        if not self.dirigido:
            nodo_destino.agregar_vecino(nodo_origen)
        return arista
    

    
    def obtener_nodo(self, valor):
        """
        Busca un nodo por su valor.
        
        retorna: El nodo si existe, 'None' si no existe
        """
        return self.nodos.get(valor)
    


    def obtener_aristas(self):
        """
        Devuelve todas las aristas del grafo.
        
        retorna: Lista de aristas
        """
        return self.aristas
    


    def obtener_nodos(self):
        """
        Devuelve todos los nodos del grafo.
        
        Returns:
            Lista de nodos
        """
        return list(self.nodos.values())
    


    def existe_arista(self, origen, destino):
        """
        Verifica si existe una arista entre dos nodos.
        
        Args:
            origen: Valor del nodo origen
            destino: Valor del nodo destino
            
        Returns:
            True si existe la arista, False si no
        """
        nodo_origen = self.obtener_nodo(origen)
        nodo_destino = self.obtener_nodo(destino)
        
        if not nodo_origen or not nodo_destino:
            return False
            
        if self.dirigido:
            return nodo_destino in nodo_origen.obtener_vecinos()
        else:
            return (nodo_destino in nodo_origen.obtener_vecinos() or 
                    nodo_origen in nodo_destino.obtener_vecinos())
        

    def eliminar_arista(self, origen, destino):
        """
        Elimina una arista entre dos nodos si existe.
        """
        nodo_origen = self.obtener_nodo(origen)
        nodo_destino = self.obtener_nodo(destino)
        if not nodo_origen or not nodo_destino:
            return False

        tam_inicial = len(self.aristas)
        self.aristas = [
            ar for ar in self.aristas
            if not (
                (ar.obtener_nodos()[0] == nodo_origen and ar.obtener_nodos()[1] == nodo_destino) or
                (not self.dirigido and ar.obtener_nodos()[0] == nodo_destino and ar.obtener_nodos()[1] == nodo_origen)
            )
        ]

        # Actualiza vecinos
        nodo_origen.obtener_vecinos().pop(nodo_destino, None)
        if not self.dirigido:
            nodo_destino.obtener_vecinos().pop(nodo_origen, None)

        return len(self.aristas) < tam_inicial


    def copia(self):
        """
        Devuelve una copia superficial del grafo (nodos y aristas).
        """
        nuevo_grafo = Grafo(self.dirigido)
        for nodo in self.obtener_nodos():
            nuevo_grafo.agregar_nodo(nodo.obtener_valor())
        for arista in self.aristas:
            origen, destino = arista.obtener_nodos()
            nuevo_grafo.agregar_arista(origen.obtener_valor(), destino.obtener_valor())
        return nuevo_grafo


    def __str__(self):
        """
        Representación en string del grafo.
        
        Returns:
            String descriptivo del grafo
        """
        tipo = "Dirigido" if self.dirigido else "No dirigido"
        nodos = ", ".join(str(nodo.obtener_valor()) for nodo in self.obtener_nodos())
        aristas = "\n".join(str(arista) for arista in self.obtener_aristas())
        
        return f"Grafo ({tipo})\nNodos: [{nodos}]\nAristas:\n{aristas}"
    


    def grado_nodo(self, valor):
        """
        Calcula el grado de un nodo (número de aristas incidentes).
        
        Args:
            valor: Valor del nodo a calcular
            
        Returns:
            El grado del nodo
        """
        nodo = self.obtener_nodo(valor)
        if not nodo:
            return 0
        
        if self.dirigido:
            # Para grafos dirigidos, calculamos grado de entrada y salida
            grado_salida = len(nodo.obtener_vecinos())
            grado_entrada = sum(1 for n in self.obtener_nodos() if nodo in n.obtener_vecinos())
            return ('Entrada='+str(grado_entrada),'Salida='+str( grado_salida))
        else:
            return len(nodo.obtener_vecinos())
        


    def archivo_grafo(self, valor, distancias=None):
        """
        Crea archivo del garfo.
        
        Args:
            valor: Valor nombre del grafo
            
        Returns:
            Archivo extencion valor.dot 
        """
        f = open(str(valor+".dot"), "w")
        f.write(str('graph '+valor+'={\n'))
        if distancias is not None:
            for nodo in self.obtener_nodos():
                # "1" [label="Raiz 1"];
                f.write(f"\"{nodo.obtener_valor()}\" "+str(distancias[nodo.obtener_valor()])+"\n")
        else:
            f.write(";\n".join(str(nodo.obtener_valor()) for nodo in self.obtener_nodos()))
            f.write(";\n")
        f.write(";\n".join(str(arista) for arista in self.obtener_aristas()))
        f.write(";\n}")
        f.close()

    ###################################################
    ###################################################
    ############# Generadores de grafos ###############

    def generar_malla(self,filas,columnas):
        """
        Genera un grafo malla con las dimensiones especificadas.
        Args:
            filas: numero de filas del grafo
            columnas: numero de columnas del grafo
        
        Returns:
            Grafo malla
        """
        
        # Conectar nodos horizontalmente
        for i in range(filas):
            for j in range(columnas - 1):
                origen = f"{i}_{j}"
                destino = f"{i}_{j+1}"
                self.agregar_arista(origen, destino)
        
        # Conectar nodos verticalmente
        for i in range(filas - 1):
            for j in range(columnas):
                origen = f"{i}_{j}"
                destino = f"{i+1}_{j}"
                self.agregar_arista(origen, destino)


    def grafoErdosReny(self,nodos,aristas):
        """
        Genera un grafo Erdös y Rényi con los nodos especificadas.
        Crea n nodos y elegir uniformemente al azar m distintos pares de distintos aristas
        Args:
            nodos: numero de nodos del grafo
            aristas: numero de aristas del grafo
        
        Returns:
            Grafo de Erdös y Rényi
        """
        # Crear nodos
        for i in range(nodos):
            self.agregar_nodo(i)
        
        i=0
        while(i<aristas):
            origen,destino=random.randint(0,nodos-1),random.randint(0,nodos-1)
            if self.existe_arista(origen,destino)==self.dirigido and origen != destino:
                self.agregar_arista(origen,destino)
                i+=1


    def grafoGilbert(self,nodos,pro):
        """
            Genera el grafo Gilbert con nodos especificos y probabilidad de conectarse a otro nodo 
            Crea n nodos y poner una arista entre cada par independiente y uniformemente con probabilidad pro
            Args:
                nodos: numero de nodos 
                pro: la probabilidad de conectarse
            Returns:
                Grafo Gilbert 
        """
        for i in range(nodos):
            self.agregar_nodo(i)
        
        for i in range(nodos):
            origen = f"{i}"
            for j in range(nodos):
                destino = f"{j}"
                if random.random() < pro and origen != destino and self.existe_arista(origen,destino)==self.dirigido :
                    self.agregar_arista(origen,destino)


    def grafoSimple(self,nodos,r):
        """
        Genera el Grafo geográfico simple con nodos espesificos y r
        Colocar n nodos en un rectángulo unitario con coordenadas uniformes (o normales) y colocar una arista 
        entre cada que distancia =< r 
        Args:
            nodos: n cantindad de nodos 
            r : la distacia maxima entre los nodos
        Returns:
                Grafo geográfico simple
        """
        for i in range(0,nodos):
            cor_x,cor_y=random.randint(0,nodos),random.randint(0,nodos)
            self.agregar_nodo(f"{cor_x}|{cor_y}")
        
        for origen in self.obtener_nodos():
            cord=(origen.obtener_valor().split("|"))
            corx1,cory1=int(cord[0]),int(cord[1])
            for destino in self.obtener_nodos():
                cord2=(destino.obtener_valor().split("|"))
                corx2,cory2=int(cord2[0]),int(cord2[1])
                if math.dist([corx1, cory1], [corx2, cory2]) <= r and self.existe_arista(origen,destino)==self.dirigido and cord!=cord2:
                    self.agregar_arista(origen.obtener_valor(),destino.obtener_valor())


    def GrafoDorogovtsevMendes(self,nodos):
        """
        Genera el Grafo Dorogovtsev-Mendes con nodos adidcionales
        Crear 3 nodos y 3 aristas formando un triángulo. 
        Después, para cada nodo adicional, se selecciona una arista al azar y se 
        crean aristas entre el nodo nuevo y los extremos de la arista seleccionada
        Args:
            nodos: Cantidad de nodos a generar
        Returns:
            Grafo de Dorogovtsev-Mendes
        """
        A,B,C = "0|0", "10|0", "5|10"
        self.agregar_arista(A,B)
        self.agregar_arista(B,C)
        self.agregar_arista(C,A)
        CorNodos=[]
        i=1
        while i<= nodos:
            AristaAle=random.choice(self.obtener_aristas())
            for nodo in AristaAle.obtener_nodos():
                CorNodos.append(nodo.obtener_valor())
            newNod=str(random.randint(-20,20))+'|'+str(random.randint(-20,20))
            if self.existe_arista(newNod,CorNodos[0])==self.dirigido:
                self.agregar_arista(newNod,CorNodos[0])
            if self.existe_arista(newNod,CorNodos[1])==self.dirigido:
                self.agregar_arista(newNod,CorNodos[1])
            CorNodos.pop()
            CorNodos.pop()
            i+=1


    def grafoBarabasiAlbert(self,nodos,costomax):
        """
        Genera el grafo de Barabási-Albert
        Colocar n nodos uno por uno, asignando a cada uno d aristas a vértices distintos de tal manera que la probabilidad 
        de que el vértice nuevo se conecte a un vértice existente costomax es proporcional a la cantidad de aristas
        Args:
            nodos : Cantidad de nodos del grafo
            costomax: numero maximo de aristas por nodo 
        Returns:
            Grafo de Barabási-Albert
        """
        
        for valnodo in range(1,nodos+1):
            self.agregar_nodo(valnodo)
            for exisN in self.obtener_nodos():
                if self.grado_nodo(exisN.obtener_valor())<costomax and exisN.obtener_valor()!=valnodo:
                    Pv=1-((self.grado_nodo(exisN.obtener_valor()))/costomax)
                    if random.random() < Pv:
                        self.agregar_arista(exisN.obtener_valor(),valnodo)

    ###################################################
    ###################################################
    ############# Algoritmos de recorrido #############
    #COMIENZA PROYECTO 2

    def BFS(self, inicio):
        """
        Búsqueda a lo ancho (Breadth-First Search)
        Construye el árbol BFS desde el nodo inicial.
        """
        arbolBFS = Grafo(dirigido=self.dirigido)
        nodo_inicio = self.obtener_nodo(inicio)
        if not nodo_inicio:
            return arbolBFS
        
        visitados = set()
        cola = deque()
        
        cola.append(nodo_inicio)
        visitados.add(nodo_inicio.obtener_valor())
        
        while cola:
            nodo_actual = cola.popleft()
            for vecino in nodo_actual.obtener_vecinos():
                valor_vecino = vecino.obtener_valor()
                if valor_vecino not in visitados:
                    visitados.add(valor_vecino)
                    cola.append(vecino)
                    arbolBFS.agregar_arista(nodo_actual.obtener_valor(), valor_vecino)
        return arbolBFS


    def DfsR(self, inicio):
        """
        Búsqueda en profundidad (DFS) recursiva.
        """
        nodo_inicio = self.obtener_nodo(inicio)
        if not nodo_inicio:
            return Grafo()
        
        visitados = set()
        arbol_dfsr = Grafo(dirigido=self.dirigido)
        
        def dfs(nodo):
            valor = nodo.obtener_valor()
            visitados.add(valor)
            for vecino in nodo.obtener_vecinos():
                if vecino.obtener_valor() not in visitados:
                    arbol_dfsr.agregar_arista(valor, vecino.obtener_valor())
                    dfs(vecino)
        
        dfs(nodo_inicio)
        return arbol_dfsr


    def DfsIte(self, inicio):
        """
        Búsqueda en profundidad iterativa (DFS).
        Construye el árbol DFS desde el nodo inicial.
        """
        nodo_inicio = self.obtener_nodo(inicio)
        if not nodo_inicio:
            return Grafo()
        
        visitados = set()
        pila = [nodo_inicio]
        arbol_dfsi = Grafo(dirigido=self.dirigido)
        
        while pila:
            nodo_actual = pila.pop()
            valor_actual = nodo_actual.obtener_valor()
            
            if valor_actual not in visitados:
                visitados.add(valor_actual)
                
                for vecino in reversed(nodo_actual.obtener_vecinos()):
                    valor_vecino = vecino.obtener_valor()
                    if valor_vecino not in visitados:
                        arbol_dfsi.agregar_arista(valor_actual, valor_vecino)
                        pila.append(vecino)
        
        return arbol_dfsi


    ###################################################
    ###################################################
    ############# Algoritmos de caminos ###############
    #COMIENZA PROYECTO 3

    def Dijkstra(self, inicio):
        """
        Algoritmo de Dijkstra para encontrar el árbol de caminos más cortos desde un nodo inicial.
        
        Args:
            inicio: Valor del nodo inicial
            
        Returns:
            Un objeto de la clase Grafo que representa el árbol de caminos más cortos,
            y un diccionario con las distancias de cada nodo.
        """
        nodo_inicio = self.obtener_nodo(inicio)
        if not nodo_inicio:
            return Grafo()
        
        # Inicializar estructuras
        distancias = {nodo.obtener_valor(): float('inf') for nodo in self.obtener_nodos()}
        distancias[inicio] = 0
        visitados = set()
        cola_prioridad = [(0, nodo_inicio)]  # (distancia, nodo)
        arbol_dijkstra = Grafo()
        
        arbol_dijkstra.agregar_nodo(inicio)
        
        while cola_prioridad:
            distancia_actual, nodo_actual = cola_prioridad.pop(0)
            
            valor_actual = nodo_actual.obtener_valor()
            
            if valor_actual in visitados:
                continue
                
            visitados.add(valor_actual)
            
            for vecino in nodo_actual.obtener_vecinos():
                valor_vecino = vecino.obtener_valor()
                
                # Suponiendo peso 1 para las aristas (como en tu código original)
                nueva_distancia = distancia_actual + 1 
                
                if nueva_distancia < distancias[valor_vecino]:
                    distancias[valor_vecino] = nueva_distancia
                    
                    # Agregar a la cola de prioridad y reordenar
                    cola_prioridad.append((nueva_distancia, vecino))
                    cola_prioridad.sort(key=lambda x: x[0])  # Ordenar por distancia
                    
                    # Agregar nodo y arista al árbol de caminos más cortos
                    # CORRECCIÓN: AgregarNodo -> agregar_nodo
                    arbol_dijkstra.agregar_nodo(valor_vecino)
                    # CORRECCIÓN: AgregarArista -> agregar_arista
                    arbol_dijkstra.agregar_arista(valor_actual, valor_vecino)
                    
        # Crear un diccionario de distancias para cada nodo y su respectivo valor de distancia
        # Esto es un formato específico para el archivo .dot
        strdistancias ={}
        for nodo, distancia in distancias.items():
            strdistancias[nodo] = f"[label=\"{inicio}_({distancia})\"];"
        
        return arbol_dijkstra, strdistancias
    
    ###################################################
    ###################################################
    ###################################################
    #COMIENZA PROYECTO 4

    def Kruskal(self):
        """
        Algoritmo de Kruskal para encontrar el árbol de expansión mínima.
        
        Returns:
            Un objeto de la clase Grafo que representa el árbol de expansión mínima
        """
        arbol_kruskal = Grafo(self.dirigido)
        # Ordenar las aristas por peso (aquí asumimos peso 1 para todas las aristas)
        aristas_ordenadas = sorted(self.aristas, key=lambda x: 1)
        # Inicializar conjuntos disjuntos para cada nodo
        conjuntos = {nodo.obtener_valor(): {nodo.obtener_valor()} for nodo in self.obtener_nodos()}
        for arista in aristas_ordenadas:
            origen = arista.obtener_nodos()[0].obtener_valor()
            destino = arista.obtener_nodos()[1].obtener_valor()
            # Verificar si los nodos de la arista están en conjuntos diferentes
            if conjuntos[origen] != conjuntos[destino]:
                # Unir los conjuntos
                conjunto_unido = conjuntos[origen].union(conjuntos[destino])
                for nodo in conjunto_unido:
                    conjuntos[nodo] = conjunto_unido
                # Agregar la arista al árbol de expansión mínima
                arbol_kruskal.agregar_arista(origen, destino)
        return arbol_kruskal

    def KruskalInverso(self):
        """
        Algoritmo de Kruskal inverso (Reverse-Delete) para encontrar el árbol de expansión mínima.
        Elimina aristas de mayor a menor peso, manteniendo el grafo conectado.
        Returns:
            Un objeto de la clase Grafo que representa el árbol de expansión mínima
        """
        # Copia del grafo original
        arbol = self.copia()
        # Ordenar aristas de mayor a menor peso (peso 1, así que solo invierte)
        aristas_ordenadas = sorted(arbol.obtener_aristas(), key=lambda x: 1,reverse=True)
        # Recorrer las aristas en orden descendente
        for arista in aristas_ordenadas:
            origen = arista.obtener_nodos()[0].obtener_valor()
            destino = arista.obtener_nodos()[1].obtener_valor()
            # Eliminar la arista
            arbol.eliminar_arista(origen, destino)
            # Verificar si el grafo sigue conectado
            if not arbol.Conectado():
                # Si se desconecta, volver a agregar la arista
                arbol.agregar_arista(origen, destino)
        return arbol

    def Conectado(self):
        """
        Verifica si el grafo esta conectado con todos los nodos  usando BFS.
        Returns:
            True si esta conectado , False no estan todos los nodos.
        """
        nodos = self.obtener_nodos()
        if not nodos:
            return "El grafo está vacío"
        arbolBfs = self.BFS(nodos[0].obtener_valor())
        
        if len(nodos) != len(arbolBfs.obtener_nodos()):
            return False
        else:
            return True

    def Prim(self):
        """
        Algoritmo de Prim para encontrar el árbol de expansión mínima.

        Returns:
            Un objeto de la clase Grafo que representa el árbol de expansión mínima
        """
        arbol_prim = Grafo(self.dirigido)
        nodos = self.obtener_nodos()
        if not nodos:
            return arbol_prim
        visitados = set()
        cola_prioridad = []
        # Comenzar desde un nodo arbitrario
        nodo_inicio = nodos[0]
        visitados.add(nodo_inicio.obtener_valor())
        arbol_prim.agregar_nodo(nodo_inicio.obtener_valor())
        # Agregar vecinos del nodo inicial a la cola de prioridad
        for vecino in nodo_inicio.obtener_vecinos():
            cola_prioridad.append((1, nodo_inicio, vecino))  # (peso, origen, destino)
        # Mientras haya nodos en la cola de prioridad
        while cola_prioridad:
            # Ordenar la cola por peso (aunque todos son 1, por si acaso)
            cola_prioridad.sort(key=lambda x: x[0])
            peso, origen, destino = cola_prioridad.pop(0)
            valor_destino = destino.obtener_valor()
            if valor_destino not in visitados:
                visitados.add(valor_destino)
                arbol_prim.agregar_nodo(valor_destino)
                arbol_prim.agregar_arista(origen.obtener_valor(), valor_destino)
                for vecino in destino.obtener_vecinos():
                    if vecino.obtener_valor() not in visitados:
                        cola_prioridad.append((1, destino, vecino))
        return arbol_prim
