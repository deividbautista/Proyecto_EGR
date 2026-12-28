import random 
import interfaz
from constantes import *

class Jugador: 
    def __init__ (self, nombre, tipo):
        # Nombre del jugador
        self.nombre_jugador = nombre
        # entidades que conforman su equipo 
        self.equipo = ''
        # que tipo de jugador es, si un jugador real o si es la maquina
        self.tipo = tipo
        
    def equipar_equipo(self, entidades_equip):
        i = 0
        if len(entidades_equip) > 3:
            return False
        else:
            for id_enty in entidades_equip:
                id_enty.id_entidad = self.nombre_jugador + str(i)
                i = i + 1
        
    @property    
    def en_partida (self): 
        vidas = len(self.equipo)
        for entidad in self.equipo:
            if entidad.verificar_vida == False:
                vidas -= 1
        return vidas > 0
            

class Entidad:
    def __init__(self, id_entidad, ph, ps, pf, pm, pve, pes, set_ataques ):
        self.nombre = ''
        self.id_entidad = id_entidad
        # point healt, puntos de salud maximos
        self.ph = ph
        
        # points sanity, puntos de cordura maximos
        self.ps = ps
        # points force, puntos de fuerza/daño
        self.pf = pf 
        # points magic, puntos de daño magico
        self.pm = pm
        # puntos de velocidad
        self.pve = pve

        # puntos de estamina maxima 
        self.pes = pes
        #experimentando con los movimientos
        self.set_ataques = set_ataques
    #-----------------------------------------------------------------------------------------
    
    # Metodo que consulta los datos (atributos de la entidad), con un formato legible en desarrollo.      
    def __str__(self):
        return f"{self.nombre}\n ---------\n PH: {self.salud}/{self.ph}\n PS: {self.cordura}/{self.ps}\n PF: {self.pf}\n PM: {self.pm}\n PVE: {self.pve}\n PES: {self.estamina}/{self.pes}\n ---------\n {self.set_ataques.keys()}" 

class EntidadJugador:
    def __init__(self, id_entidad_jugador, especie, seudonimo, ataques_equipados):
        
        self.id = id_entidad_jugador
        self.especie = especie
        self.seudonimo = seudonimo
        self.ataques_equipados = ataques_equipados
        # stats variables
        self.salud = especie.ph
        self.cordura = especie.ps
        self.estamina = especie.pes
        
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
        self.salud = min(self.especie.ph, self.salud + cant_curacion)
    #---------------------------------------------------------------------------------------- 
    
    def restaurar_pes(self, cant_pes):
        self.estamina = min(self.especie.pes, self.estamina + cant_pes)
    #---------------------------------------------------------------------------------------- 
    
    def ejecutar_movimiento(self, movimiento, objetivo):
        
        est = int(movimiento.get("estamina"))
        cant = int(movimiento.get("cant"))
        
        if self.uso_estamina(est) and self.verificar_vida:
            if movimiento.get("tipo") == TIPO_DF:
                fuerza = self.especie.pf
                dano_calculado =int (fuerza * cant/100)
                objetivo.recibir_dano(dano_calculado)
                # log de prueba para registrar el daño
                return f"Causaste todo este daño: {dano_calculado}"
            elif movimiento.get("tipo") == TIPO_REP_VIDA:
                vida_maxima = self.especie.ph
                cant_curacion = int (vida_maxima * cant/100)
                self.curar(cant_curacion)
                return f"Te curaste: {cant_curacion} puntos de salud"
                # Restaurar estamina
            elif movimiento.get("tipo") == TIPO_REP_ESTAMINA:
                estamina_maxima = self.especie.pes
                cant_estamina = int (estamina_maxima * cant/100)
                self.restaurar_pes(cant_estamina)
                return f"Recuperaste {cant_estamina} PES"
            else:
                print("Ocurrio un error en la validacion del tipo de ataque")  
        else:
            return False
    #-----------------------------------------------------------------------------------------
    
    # Metodo para consultar el estado de los puntos de salud de la entidad.
    @property
    def verificar_vida(self):
        return self.salud > 0
        
    def __getattr__(self, atributo):
        return getattr(self.especie, atributo)
    
    def __str__(self):
        return f"{self.seudonimo}\n{self.especie.salud}"
        
        

#Objetos de la clase entidad
#-----------------------------------------------------------------------------------------           
# Set de movimientos de la especie gato fantasma
movimientos_gato_fant = {
    "Zarpazo": {"obj":"rival","tipo":"DF", "cant": 40, "estamina": 30},
    "Morder": {"obj":"rival","tipo":"DF", "cant": 60, "estamina": 35},
    "Acechar" : {"obj":"propio","tipo":"Rep_Vida", "cant": 40, "estamina": 40},
    "Descansar" : {"obj":"propio","tipo":"Rep_Estamina", "cant": 40, "estamina": 0} 
}
# Primer plantilla de especie      
gato_fantasma = Entidad(id_entidad=(1), ph=int(140), ps=int(50), pf=int(170), pm=int(30), pve=int(97), pes=int(90), set_ataques=(movimientos_gato_fant))
gato_fantasma.nombre =  ("gato_fantasma")

# movimientos genericos
movimiento_generico = {
    "Golpe_basico": {"obj":"rival", "tipo":"DF", "cant": 40, "estamina": 30},
    "Descansar" : {"obj":"rival", "tipo":"Rep_Estamina", "cant": 40, "estamina": 0}
}
muñeco_de_pruebas = Entidad(id_entidad=(2), ph=int(200), ps=int(200), pf=int(100), pm=int(100), pve=int(100), pes=int(100), set_ataques=(movimiento_generico))
muñeco_de_pruebas.nombre = ("muñeco_de_pruebas") 
#-----------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------
#Objetos de la clase jugador
#-----------------------------------------------------------------------------------------    
jugador_1 = Jugador(nombre=("Yulieth"), tipo=("natural"))
jugador_1.equipo = ([
    EntidadJugador(id_entidad_jugador=(0), especie=(gato_fantasma), seudonimo=("curri"), ataques_equipados= gato_fantasma.set_ataques)
])

computador = Jugador(nombre=("CPU_1"), tipo=("artificial"))
computador.equipo = ([
    EntidadJugador(id_entidad_jugador=(0), especie=(muñeco_de_pruebas), seudonimo=("muñeco_1"), ataques_equipados= gato_fantasma.set_ataques),
    EntidadJugador(id_entidad_jugador=(1), especie=(muñeco_de_pruebas), seudonimo=("muñeco_2"), ataques_equipados= gato_fantasma.set_ataques),
    EntidadJugador(id_entidad_jugador=(2), especie=(muñeco_de_pruebas), seudonimo=("muñeco_3"), ataques_equipados= gato_fantasma.set_ataques)
])
#-----------------------------------------------------------------------------------------

# Ciclo while que simula de manera temporal el juego con la condicion de la vida de la entidad.
def jugando(jugador_1, jugador_2):
    
    alertas = ""
    turnos =[jugador_1, jugador_2]
    select_turno = random.choice([0,1])
    
    with interfaz.pantalla_completa():
        while jugador_1.en_partida == True and jugador_2.en_partida == True :
            
            # muestra en una interfaz con rich los datos de los jugadores
            interfaz.dibujar_pantalla(jugador_1, jugador_2, alertas)
            
            # se define el turno del atacante y el oponente durante el turno debido a una desicion random en una posicion en la lista turnos que guarda tanto a jugador 1 como a jugador 2
            atacante = turnos[select_turno]
            oponente = turnos[1-select_turno]
            
            # print(estado_combate)      
            if turnos[select_turno].tipo == "natural":
                ## pendiente el sistema de combate desarrollar que el submenu tambien pueda escojer 
                movimiento_en_turno, objetivo_seleccionado = interfaz.seleccion_general_combate(atacante.equipo[0].ataques_equipados, oponente.equipo)
                    
                # # designamos la variable movimiento en turno sea igual al valor numerico del select, osea la posicion del argumento que se utiliza dentro de la lista de los ataques para indicar su nombre
                # movimiento_en_turno = nombres_movimientos[select]
                atq_seleccionado = atacante.equipo[0].ataques_equipados.get(movimiento_en_turno)
                
                if objetivo_seleccionado == None:
                    obj_seleccionado = 0
                else:
                    obj_seleccionado = oponente.equipo[objetivo_seleccionado]
                ## las alertas deberian manejarse solo con los estados o en cuyo caso con las cantidades de daño calculado para pode rhacer alertas personalizadas
                ## queda PENDIENTE
                alertas= atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, obj_seleccionado)
                # finalmente en la siguiente linea de codigo, llamamos tanto el metodo de ejecutar movimiento como guardamos lo que retorna este metodo en las alertas para imprimirlas en pantalla
                if alertas == False:
                    select_turno = select_turno
                    alertas = ("Estamina insuficiente...")
                elif alertas != False:
                    # Alterna los turnos 
                    select_turno = 1 - select_turno                
            # Elif diseñado para ejecutar una pequeña y temporal inteligencia aritificial que ejecute un ataque :3  
            elif turnos[select_turno].tipo == "artificial":
                interfaz.pausa_activa()
                nombres_movimientos = list(atacante.equipo[0].ataques_equipados.keys())
                if atacante.equipo[0].estamina >= 30:
                    atq_seleccionado = atacante.equipo[0].ataques_equipados.get(nombres_movimientos[0])
                    atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, oponente.equipo[0])
                    alertas= "Te causaron daño"
                else:
                    atq_seleccionado = atacante.equipo[0].ataques_equipados.get(nombres_movimientos[1])
                    atacante.equipo[0].ejecutar_movimiento(atq_seleccionado, oponente.equipo[0])
                    alertas= "El enemigo ha recargado"
                # Alterna los turnos 
                select_turno = 1 - select_turno
                
    interfaz.dibujar_pantalla(jugador_1, jugador_2, alertas)      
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


