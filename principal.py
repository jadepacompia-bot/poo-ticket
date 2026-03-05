#Jade Pacompia
from administrar_ticket import AdministrarTicket

def menu():
    print("===============================================================")
    print("NOMBRE: JADE PACOMPIA")
    print("===============================================================")
    print("Bienvenido al sistema de tickets")
    print("===============================================================")
    print("1. Agregar Tickets")
    print("2. Listar Tickets")
    print("3. Editar Tickets")
    print("4. Eliminar Tickets")
    print("5. Priorizar Tickets")
    print("6. Salir")
    print("===============================================================")

def principal():
    administrador = AdministrarTicket()

    while True:
        menu()
        opcion = input("Porfavor ingrese una opción:")
        if opcion == "1":
            nombre = input("Nombre de ticket: ")
            fecha = input("Fecha (DD-MM-YYYY): ")
            prioridad = input("Prioridad 1, 2, 3 : ")

            administrador.agregar_ticket(nombre, fecha, prioridad)
        
        elif opcion == "2":
            tickets = administrador.listar_tickets()
            for i in tickets:
                print(f"{i.id}-{i.nombre}-{i.fecha}-{i.prioridad}")
        elif opcion == "3":
            print("Falta implementar Editar tickets")
        elif opcion == "4":
            print("Falta implementar Eliminat Tickets")
        elif opcion == "6":
            print("Gracias por usar el sistema ")                        
            break
        else:
            print("Opcion invalida, vuelve a intentar")
principal()

    

