#Jade Pacompia
class Ticket:
    #Atributos = variables = propiedades
    #Constructor
    #Metódos

    #Declarando atributos
    id : int = None
    nombre : str = None
    fecha : str = None
    prioridad : str = None


    def __init__(self, id, nombre, fecha, prioridad):
        self.id = id
        self.nombre = nombre
        self.fecha = fecha
        self.prioridad = prioridad
