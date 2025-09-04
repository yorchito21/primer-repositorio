#agenda
contacto = []

def agregar_coctactos(nombre, telefono)
    contacto.append({"nombre": nombre, "telefono":telefono})

def listar_contactos():
    print("\nlista de contactos : ")
    for c in contacto :
        print(f"{c["nombre"]}" - {c["telefono"]})

def buscar_contacto():
    for c in contacto:
        if c ["nombre"].lower() == nombre.lower():
            print(f"contacto encontrado {c['nombre']} - {c['telefono']}")
            return
        print("contacto no encontrado")



listar_contactos()

#nombre = input("ingrese el nombre :" )
#telefono = input("ingrese el telefono :" )
#agregrar_contacto(nombre, telefono)
#print("contacto agregado")
while 