from personajes import jugador_del_juego
from variables import no_linchado, victoria_lobos, victoria_aldeanos,partida_continua
class gestorPartida:  
    def __init__(self):
        self.jugadores =[]

    def anadirJugador(self, nombre, type):  
        self.jugadores.append(jugador_del_juego(nombre,type)) 
        
    def VotacionDia(self, NombreVotado):
        for j in self.jugadores:
            if j.Nombre == NombreVotado:
                if j.esta_vivo:
                    j.esta_vivo=False
                    return "El pueblo ha linchado a " + NombreVotado + " en la hoguera."
        return no_linchado  
        

    def ComprobarVictoria(self):  
        
        lobos_vivos = sum(1 for j in self.jugadores if j.rol == "lobo" and j.esta_vivo)
        rol_asignado = sum(1 for j in self.jugadores if j.rol != "lobo" and j.esta_vivo)
        
        if lobos_vivos >= rol_asignado:
            return victoria_lobos
        elif lobos_vivos ==0:
            return victoria_aldeanos
        return partida_continua