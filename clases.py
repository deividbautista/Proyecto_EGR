from pick import pick
import random 

class Jugador: 
    def __init__ (self, nombre, entidades_equip, tipo):
        # Nombre del jugador
        self.nombre_jugador = nombre
        # entidades que conforman su equipo 
        self.equipo = entidades_equip
        # que tipo de jugador es, si un jugador real o si es la maquina
        self.tipo = tipo
    
    @property    
    def en_partida (self): 
        vidas = len(self.equipo)
        for entidad in self.equipo:
            if entidad.verificar_vida == False:
                vidas -= 1
        return vidas > 0
            

class Entidad:
    def __init__(self, ph, ps, pf, pm, pve, pes, movimientos_equipados ):
        self.nombre = ''
        self.salud = ph
        # point healt, puntos de salud maximos
        self.ph = ph
        self.cordura = ps
        # points sanity, puntos de cordura maximos
        self.ps = ps
        # points force, puntos de fuerza/daño
        self.pf = pf 
        # points magic, puntos de daño magico
        self.pm = pm
        # puntos de velocidad
        self.pve = pve
        self.estamina = pes
        # puntos de estamina maxima 
        self.pes = pes
        #experimentando con los movimientos
        self.movimientos_equipados = movimientos_equipados
    #-----------------------------------------------------------------------------------------
        
    # Metodo para recibir y coptar el daño, utiliza la palabra clave isdigit parqa verificar que se 
    # este recibiendo un dato valido, osea un int si cumple la condicional procesa el daño, si no 
    # devuelve un mensaje de error, en desarrollo...
    def recibir_dano(self, dano_calculado):
        
        if isinstance(dano_calculado, int) :
            dano_recibido = int(dano_calculado) 
            self.salud = max(0, self.salud - dano_recibido)
        else:
            print("El valor ingresado no es valido")
    #----------------------------------------------------------------------------------------
        
    def uso_estamina(self, estamina_usada):
        estamina_usada = int(estamina_usada) 
        if self.estamina >= estamina_usada:
            self.estamina = max(0, self.estamina - estamina_usada)
            return True
        else:   
            return False
    #----------------------------------------------------------------------------------------
    
    def curar(self, cant_curacion):
        self.salud = min(self.ph, self.salud + cant_curacion)
    #---------------------------------------------------------------------------------------- 
    
    def restaurar_pes(self, cant_pes):
        self.estamina = min(self.pes, self.estamina + cant_pes)
    #---------------------------------------------------------------------------------------- 
    
    def ejecutar_movimiento(self, movimiento, objetivo):
        
        est = int(movimiento.get("estamina"))
        cant = int(movimiento.get("cant"))
        
        if self.uso_estamina(est):
            if movimiento.get("tipo") == "DF":
                fuerza = self.pf
                dano_calculado =int (fuerza * cant/100)
                objetivo.recibir_dano(dano_calculado)
                # log de prueba para registrar el daño
                return f"Causaste todo este daño :O: {cant}"
            elif movimiento.get("tipo") == "Rep_Vida":
                self.curar(cant)
                return f"Te curaste: {cant} puntos de salud"
                # Restaurar estamina
            elif movimiento.get("tipo") == "Rep_Estamina":
                self.restaurar_pes(cant)
                return f"Recuperaste {cant} PES"
            else:
                print("Ocurrio un error en la validacion del tipo de ataque")  
        else:
            return("Estamina insuficiente")
    #-----------------------------------------------------------------------------------------
    
    # Metodo para consultar el estado de los puntos de salud de la entidad.
    @property
    def verificar_vida(self):
        return self.salud > 0
    #-----------------------------------------------------------------------------------------
    
    # Metodo que consulta los datos (atributos de la entidad), con un formato legible en desarrollo.      
    def __str__(self):
                return f"{self.nombre}\n ---------\n PH: {self.salud}/{self.ph}\n PS: {self.cordura}/{self.ps}\n PF: {self.pf}\n PM: {self.pm}\n PVE: {self.pve}\n PES: {self.estamina}/{self.pes}\n ---------\n {self.movimientos_equipados.keys()}" 

#Objetos de la clase entidad
#-----------------------------------------------------------------------------------------           
#habilidades de primer entidad beta
movimientos_gato_fant = {
    "Zarpazo": {"tipo":"DF", "cant": 40, "estamina": 30},
    "Morder": {"tipo":"DF", "cant": 60, "estamina": 35},
    "Acechar" : {"tipo":"Rep_Vida", "cant": 40, "estamina": 40},
    "Descansar" : {"tipo":"Rep_Estamina", "cant": 40, "estamina": 0} 
}
# Primer entidad beta        
gato_fantasma = Entidad(ph=int(140), ps=int(50), pf=int(170), pm=int(30), pve=int(97), pes=int(90), movimientos_equipados=(movimientos_gato_fant))
gato_fantasma.nombre =  (input('Bautice a su entidad: '))

# Entidad de prueba
movimiento_generico = {
    "Golpe_basico": {"tipo":"DF", "cant": 40, "estamina": 30},
    "Descansar" : {"tipo":"Rep_Estamina", "cant": 40, "estamina": 0}
}
muñeco_de_pruebas = Entidad(ph=int(200), ps=int(200), pf=int(100), pm=int(100), pve=int(100), pes=int(100), movimientos_equipados=(movimiento_generico))
muñeco_de_pruebas.nombre = ("muñeco_de_pruebas") 
#-----------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------
#Objetos de la clase jugador
#-----------------------------------------------------------------------------------------    
jugador_1 = Jugador(nombre=("Yulieth"), entidades_equip=[gato_fantasma], tipo=("natural"))

computador = Jugador(nombre=("CPU_1"), entidades_equip=[muñeco_de_pruebas], tipo=("artificial"))
#-----------------------------------------------------------------------------------------

# Ciclo while que simula de manera temporal el juego con la condicion de la vida de la entidad.
def jugando(jugador_1, jugador_2):
    
    alertas = ""
    alerta2 = ""
    alerta3 = jugador_1.en_partida
    
    turnos =[jugador_1, jugador_2]
    select_turno = random.choice([0,1])
    
    while jugador_1.en_partida == True and jugador_2.en_partida == True :
        
        estado_combate = (
            f"TÚ: {jugador_1.nombre_jugador}\n"
            f"----------------------------------\n"
            f"Entidad: {jugador_1.equipo[0].nombre}\n"
            f"TAMOS VIVOS MI GENTE\nPH: {jugador_1.equipo[0].salud}/{jugador_1.equipo[0].ph} \n"
            f"PES: {jugador_1.equipo[0].estamina}/{jugador_1.equipo[0].pes} \n"
            f"----------------------------------\n"
            #---------------------------------------------------
            f"ENEMIGO: {jugador_2.equipo[0].nombre}\n"
            f"CONTINUA CON VIDA\nPH: {jugador_2.equipo[0].salud}/{jugador_2.equipo[0].ph} \n"
            f"PES: {jugador_2.equipo[0].estamina}/{jugador_2.equipo[0].pes} \n"
            f"{alertas}\n"
            f"{alerta2}\n"
            f"{alerta3}"
        )
        
        atacante = turnos[select_turno]
        oponente = turnos[1-select_turno]
        
        if turnos[select_turno].tipo == "natural":
            
            # Lista de nombnre de los ataques para poder utilizar los valores que guarde el select de pick
            nombres_movimientos = list(atacante.equipo[0].movimientos_equipados.keys())
            
            # ciclo for que recorre la lista de atques con sus respectivas caracteristicas
            opciones = [
                f"{mov} : {info["tipo"]} : {info["cant"]} / gasta {info["estamina"]} PES"
                for mov, info in atacante.equipo[0].movimientos_equipados.items()
            ]
            
            # Sintaxis para el uso del select, en el que le pasamos las opciones con el for anterior, le pasamos el titilo y finalemte deifnimos el indicador que queremos usar.
            _, select = pick(opciones, estado_combate, indicator="=>")
                
            # designamos la variable movimiento en turno sea igual al valor numerico del select, osea la posicion del argumento que se utiliza dentro de la lista de los ataques para indicar su nombre
            movimiento_en_turno = nombres_movimientos[select]
            atq_seleccionado = atacante.equipo[0].movimientos_equipados.get(movimiento_en_turno)

            # finalmente en la siguiente linea de codigo, llamamos tanto el metodo de ejecutar movimiento como guardamos lo que retorna este metodo en las alertas para imprimirlas en pantalla
            alertas= atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, oponente.equipo[0])
            
        elif turnos[select_turno].tipo == "artificial":
            nombres_movimientos = list(atacante.equipo[0].movimientos_equipados.keys())
            if atacante.equipo[0].estamina >= 30:
                atq_seleccionado = atacante.equipo[0].movimientos_equipados.get(nombres_movimientos[0])
                alerta2= "turno del enemigo"
                atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, jugador_1.equipo[0])
            else:
                atq_seleccionado = atacante.equipo[0].movimientos_equipados.get(nombres_movimientos[1])
                alerta2= "turno del enemigo"
                atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, oponente.equipo[0])
            
        select_turno = 1 - select_turno
            
    print("---------------------------")
    if jugador_1.en_partida == False:
        print("MORISTE COLEGA")
    elif jugador_2.en_partida == False:
        print(f"ASESINASTE A: {jugador_2.equipo[0].nombre}")
        
    print("TERMINO LA PARTIDA")
    
# jugador_1.en_partida
            
jugando(jugador_1, computador)

# gato_fantasma.jugando(muñeco_de_pruebas)
# print(gato_fantasma.verificar_vida(), 'con: ', gato_fantasma.salud)




