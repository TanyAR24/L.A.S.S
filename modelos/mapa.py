import random #permite generar valores aleatorios

#constantes definidas globalmente para poder usarlos en grafico_mapa
PISO=0
PARED=1
CAJA=2
ENEMIGO=3
JUGADOR=4
PARED_BORDE=5

class Mapa:
    def __init__(self, ancho, alto):
        self.ancho=ancho #dimensiones del mapa
        self.alto=alto

        """matriz del mapa como una lista de listas"""
        self.matriz=[]#es una lista de listas que va a contener las filas del mapa
        self.cantidad_cajas=2
    
    #metodo para bordear el mapa
    def bordes_mapa(self):
        """metodo para poder crearle bordes al mapa y asi el jugador no puede salirse de la pantalla"""
        #construir el mapa vacio de PISO creando una lista de listas
        for fila in range(self.alto): #recorre el alto del mapa -> el numero de filas
            nueva_fila=[]#nueva lista vacia-> representa una fila en la matriz
            for columna in range(self.ancho):#recorre el ancho del mapa -> el numero de columnas de cada fila
                nueva_fila.append(PISO)# para agregar el valor PISO(0)
            self.matriz.append(nueva_fila) #agregamos la fila completa a la matriz(listas de listas)

        #agregar pared en el borde superior e inferior
        #agregar paredes a las columnas
        for fila in range(self.alto):
            """este for se encarga de agregar borde al mapa con el valor 1 en la primera y ultima fila"""
            self.matriz[fila][0]=PARED_BORDE#primera columna de cada fila
            self.matriz[fila][self.ancho-1]=PARED_BORDE#ultima columna de cada fila

        #agregar paredes a las filas
        for columna in range(self.ancho):
            """este for se encarga de agregar borde al mapa con el valor 1 en la primera y ultima columna"""
            self.matriz[0][columna]=PARED_BORDE#primera fila de cada columna
            self.matriz[self.alto-1][columna]=PARED_BORDE#ultima fila de cada columna

    #metodo para pared dentro del mapa
    def paredes_internas(self, cantidad_paredes=5, tamanio= 3):#tamanio es cuantas celdas ocupa c/u y cantidad_paredes es cuantas se van a colocar
        """agrega paredes en el mapa horizontales y verticales aleatoriamente"""
        paredes_colocadas=0
        while paredes_colocadas< cantidad_paredes:
            orientacion=random.choice(["vertical", "horizontal"])#elige aleatoriamente como es la pared
            if orientacion=="vertical":
                #coordenadas random donde se va a colocar la pared
                x= random.randint(1,self.ancho-2)#sin tocar los bordes elige un numero aleatorio
                y= random.randint(1,self.alto-2)

                #para verificar que sea piso la celda
                if all(self.matriz[y+i][x]==PISO for i in range(tamanio)):#para verificar que todas las celdas desde (pos-> x,y) para abajo(tamanio) esten vacias
                    #self.matriz[y+i][x]-> accede a la columna fija x y filas consecutivas y+1...
                    for i in range(tamanio):#se recorre de nuevo la secuencia y se asigna PARED
                        self.matriz[y+i][x]=PARED #coloca pared vertical
                    paredes_colocadas+=1
            else: #horizontal
                x = random.randint(1, self.ancho - tamanio - 1)# se usa -tamanio y -1 para evitar salirse del mapa y colocar varias celdas seguidas 
                y = random.randint(1, self.alto - 2)

                # para verificar que sea piso la celda
                if all(self.matriz[y][x+i] == PISO for i in range(tamanio)):
                    for i in range(tamanio):
                        self.matriz[y][x+i] = PARED#coloca pared horizontal
                    paredes_colocadas += 1

    #metodo para las cajas 
    def cajas_aleatorias(self):
        """metodo para poder poner cajas aleatorias en el mapa"""
        #estas tres variables controlan cuantas cajas ya se colocaron y evita un bucle infinito si no hay espacio
        colocadas=0
        intentos=0
        max_intentos=100
        while colocadas<self.cantidad_cajas and intentos<max_intentos:
            x=random.randint(1, self.ancho-2)#posicion aleatoria x, sin tocar bordes
            y=random.randint(1,self.alto-2)#posicion aleatoria y, sin tocar bordes
            if self.matriz[y][x]==PISO:#si esa celda esta vacia ponemos caja en esa posicion, filas[y]celdas[x]
                self.matriz[y][x]=CAJA
                colocadas+=1
            intentos+=1
        
    