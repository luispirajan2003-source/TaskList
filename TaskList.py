#Listas - Funciones - Menus - Exepciones

tareas = []

#Contador 

nexId = 1

def menu():
    print("TASKLIST")
    print("1. Agregar Tarea")
    print("2. Listar Tarea")
    print("3. Marcar Tarea Realizada")
    print("4. Eliminar Tarea")
    print("5. Salir")
    

def listar():
    
    if not tareas: #not pregunta... si no hay tareas haga xx
        print ("No hay tareas")
        return
    
    print("\n ID | ESTADO | TITULO ")
    
    # t representa id, titulo, estado, segmenta las elemento de las tareas 
    
    for t in tareas:
        estado = "OK" if t [2] else "NOT"
        print(f"{t[0]:<3} |´{estado} | {t[1]}")
        
        
def agregar():
    global nexId #Al parametrizar y ver de forma Global asignamos la funcion
    
    titulo = input("Titulo: ".strip()) #Strip permite eliminar espacios en el momento que se colocan
    if not titulo:
        print("Titulo Vacio")
        return
    tareas.append ([nexId,titulo,False])#append permite agregar al final del elemento   y False permite designar el estado 
    nexId += 1
    print("Tarea Agregada")
    

def marcarTarea():
    if not tareas:
        print("No hay tareas")
        return
    
    try:  #try y except  sirven para manejar errores y excepciones de manera controlada, evitando que el programa se bloquee inesperadamente
        tid = int(input("Id de la tarea a marcar como realizada").strip())
    except ValueError:
        print("Id invalido")
        return
    
    for t in tareas:
        if t[0] == tid:
            t[2] = True
            print ("Tarea realizada")
            return

    print("No existe el valor") # El valueError nos ayuda a decirle al usuario que el valor ingresado no corresponde al designado, pero si el usuario ingresa un valor que si corresponde, pero no se encuentra en la lista nos dara este mensaje como resultado

def eliminar():
    
    if not tareas:
        print("No hay tareas")
        return
    
    try: 
        tid = int(input("Id de la tarea que desea eliminar").strip())
    except ValueError:
        print("Id invalido")
        return 
    
    for i,t in enumerate(tareas): #Un itereador recorre caracteristicas el otro las tareas
        if t[0] == tid:
            del tareas[i] # Del permite Eliminar, en este caso le decimo elimina tareas en la pocision i 
            print("tareas eliminada")
            
    print("No existe el Id a eliminar")
    
#MENU / en Bucle

while(True): #Mientras sea verdadero
    menu()
    
    opc = input ("digite la opcion: ").strip()
    
    if opc == "1":
        agregar()
    elif opc =="2":
        listar()
    elif opc =="3":
        marcarTarea()  
    elif opc =="4":
        eliminar()
    elif opc =="5":
        print("hasta la proxima.....") #break es para el programa
        break
    else:
        print("Opcion Invalida")
        