from pick import pick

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
        
        est = movimiento.get("estamina")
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
                print("Te curaste:", cant, "puntos de salud")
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
    
    # def muerte(self):
    #     if self.salud:
    #         print("Aun no muere!!!")
    #     else:
    #         print({self.nombre}, "Ha caido en combate.")
    
    # Ciclo while que simula de manera temporal el juego con la condicion de la vida de la entidad.
    def jugando(self, enemigo):
        alertas = ""
        while self.verificar_vida == True and enemigo.verificar_vida == True :
            
            estado_combate = (
                f"TÚ: {self.nombre}\n"
                f"TAMOS VIVOS MI GENTE\nPH: {self.salud}/{self.ph} \n"
                f"PES: {self.estamina}/{self.pes} \n"
                f"----------------------------------\n"
                #---------------------------------------------------
                f"ENEMIGO: {enemigo.nombre}\n"
                f"CONTINUA CON VIDA\nPH: {enemigo.salud}/{enemigo.ph} \n"
                f"PES: {enemigo.estamina}/{enemigo.pes} \n"
                f"{alertas}"
            )
        
            nombres_movimientos = list(self.movimientos_equipados.keys())
            # for movimiento, info in self.movimientos_equipados.items():
            #     print(movimiento,":", info["tipo"],":",info["cant"], "/ gasta ",info["estamina"], " PES")
            opciones = [
                f"{mov} : {info["tipo"]} : {info["cant"]} / gasta {info["estamina"]} PES"
                for mov, info in self.movimientos_equipados.items()
            ]
            
            _, select = pick(opciones, estado_combate, indicator="=>")
                
            # expr = self.movimientos_equipados.get("zarpazo")
            # atqs = list(expr.values())
            # print (atqs[0])
            # print (f"\n{self.movimientos_equipados}")
            # expr = self.ataques_equipados.get("zarpazo")
            # atqs = list(expr.values())
            # print (atqs[0])
            
            movimiento_en_turno = nombres_movimientos[select]
            atq_seleccionado = self.movimientos_equipados.get(movimiento_en_turno)
            # print(atq_seleccionado)
            # danotemp = (input('Ingrese daño: '))
            # este calculo de estamina no es definitivc se va usar otro metodo para calcular la estamina con los actaques de la entidad pero lo usamos como ejemplo
            # calculo_dano = int(danotemp)
            # esatamina_calculada = (calculo_dano * 50) / 100
            alertas= self.ejecutar_movimiento(atq_seleccionado, enemigo)
        print("---------------------------")
        if self.salud <= 0:
            print("MORISTE COLEGA")
        elif enemigo.salud <= 0:
            print(f"ASESINASTE A:{enemigo.nombre}")
            
        print("TERMINO LA PARTIDA")
            
    # Metodo que consulta los datos (atributos de la entidad), con un formato legible en desarrollo.      
    def __str__(self):
                return f"{self.nombre}\n ---------\n PH: {self.salud}/{self.ph}\n PS: {self.cordura}/{self.ps}\n PF: {self.pf}\n PM: {self.pm}\n PVE: {self.pve}\n PES: {self.estamina}/{self.pes}\n ---------\n {self.movimientos_equipados.keys()}" 
            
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
    "Descansar" : {"tipo":"Rep_Estamina", "cant": 40, "estamina": 0}
}
muñeco_de_pruebas = Entidad(ph=int(200), ps=int(200), pf=int(100), pm=int(100), pve=int(100), pes=int(100), movimientos_equipados=(movimiento_generico))
muñeco_de_pruebas.nombre = ("muñeco_de_pruebas") 


gato_fantasma.jugando(muñeco_de_pruebas)
# print(gato_fantasma.verificar_vida(), 'con: ', gato_fantasma.salud)




