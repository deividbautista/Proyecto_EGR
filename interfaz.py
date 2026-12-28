import questionary
from constantes import *
from rich.console import Console 
from rich.panel import Panel
from rich.theme import Theme
from rich.columns import Columns
from rich.table import Table
import random
import time

tema_dracula = Theme ({
    "titulo": "bold #bd93f9",      # Púrpura suave
    "info": "#8be9fd",             # Cian claro
    "exito": "bold #50fa7b",       # Verde menta
    "alerta": "#ffb86c",           # Naranja pastel
    "error": "bold #ff5555",       # Rojo coral
    "acento": "#f5c2e7",          # Blanco hueso
    "apagado": "#6272a4",       # Gris oscuro
    "sutil": "italic #6272a4"      # Gris azulado
})

console = Console(theme=tema_dracula)

# Subfuncion que resuelve el mostrar los ataques por medio de un menu y capturar el valor que el usuario desea
def _seleccionar_ataques(ataques):
    # mostrar ataques en menu
    opciones = []
    for nombre, info in ataques.items():
        opciones.append(questionary.Choice(f"{nombre} : {info["tipo"]} : {info["cant"]}% / gasta {info["estamina"]} PES", value=(nombre, info["obj"])))

    respuesta = questionary.select("Selecciona tu ataque", choices=opciones).unsafe_ask()
    return respuesta
# Subfuncion que resuelve el mostrar los objetivos por medio de un menu y capturar el valor que el usuario desea
def _seleccionar_objetivo(objetivos):
    opciones = []
    for objetivo in objetivos:
        if objetivo.verificar_vida:
            opciones.append(questionary.Choice(f"Seudonimo: {objetivo.seudonimo} | PH:{objetivo.salud}/{objetivo.ph}", value=objetivo.id))
    opciones.append(questionary.Choice("← Volver", value="volver"))
    
    respuesta = questionary.select("Escoje tu objetivo", choices=opciones).unsafe_ask()
    return respuesta

def seleccion_general_combate(ataques, objetivos):
    while True:
        ataque_sele, obj_atq = _seleccionar_ataques(ataques)
        if obj_atq == PROPIO:
            return ataque_sele, None
        objetivo_sele = _seleccionar_objetivo(objetivos)
        if objetivo_sele == VOLVER:
            continue
        return ataque_sele, objetivo_sele
    
# Apartado para diseñar la barra interactiva de vida
def _barra_de_vida(actual, maxima, longitud=14):
    relleno = round(max(1, longitud * actual / maxima))
    barra_actual = "█" * relleno + "░" * (longitud - relleno)
    if actual > 0:
        return f"{actual}/{maxima} {barra_actual}"
    elif actual <= 0:    
        relleno = 0
        barra_actual = "█" * relleno + "░" * (longitud - relleno)
        return barra_actual
# Apartado para llenar las celdas de las table de las entidades
def _info_celda(entidad):
    if entidad.verificar_vida:
        return f"[info]PH: {_barra_de_vida(entidad.salud, entidad.ph)}\nPES: {entidad.estamina}/{entidad.pes}[/info]"
    return  f"[red]PH: {_barra_de_vida(entidad.salud, entidad.ph)}X\nDERROTADO...[/red]"
    
def _nombre_columna(entidad):
    if entidad.verificar_vida:
        return f"{entidad.seudonimo}"
    return f"[apagado]*[s]{entidad.seudonimo}[/s]*[/apagado]"


# Funcion diseñada para construir la table que englobe todas las criaturas equipadas del combatiente
def mostrar_entidades(jugador):
    stast_enty = []
    tabla_entidad = Table (border_style="acento", header_style="error", expand=True)
    
    entidades = jugador.equipo
    for enty in entidades:
        tabla_entidad.add_column(f"{_nombre_columna(enty)}") 
        # info.append(enty.salud)
        info = (f"{_info_celda(enty)}")
        stast_enty.append(info)
            
    tabla_entidad.add_row(*stast_enty)
    return tabla_entidad

def mostrar_estado_jugadores(jugador_1, jugador_2):
        
    jugador1 = Panel(mostrar_entidades(jugador_1), title=f"[titulo]{jugador_1.nombre_jugador}[/titulo]", border_style="sutil")
    jugador2 = Panel(mostrar_entidades(jugador_2), title=f"[titulo]{jugador_2.nombre_jugador}[/titulo]", border_style="sutil")

    console.print(Columns([jugador1, jugador2], equal=True))
    
def dibujar_pantalla(jugador_1, jugador_2, alertas):
    console.clear()
    mostrar_estado_jugadores(jugador_1, jugador_2)
    console.rule(alertas, align="left")
    console.print()

def pantalla_completa():
    return console.screen(hide_cursor=False)

def pausa_activa():
    with console.status("[italic]Enemigo calculando...[/italic]"):
        time.sleep(random.uniform(1,3))