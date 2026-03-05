#Jade Pacompia
from ticket import Ticket

class AdministrarTicket:

    tickets = []
    siguiente_id = 1
    #tickets.append([1, "Falla tecnica", "05-03-2026", 1])
    
    #print(tickets)
    #tickets.append([2, "Calentamiento pc", "05-03-2026", 2])
    #print(tickets)

    def agregar_ticket(self, nombre, fecha, prioridad):
        ticket = Ticket(self.siguiente_id, nombre, fecha, prioridad)
        self.tickets.append(ticket)
        self.siguiente_id += 1
    def listar_tickets(self):
        return self.tickets


