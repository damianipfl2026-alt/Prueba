# ejemplo_proyecto.py
# Unificación de Ejemplo_proyecto.txt.md, ejemplo_proyecto.txt.md y Proyecto_integrador_agenda.txt.md
# PROYECTO INTEGRADOR / AGENDA DE CONTACTOS

import os  # libreria con funciones para manejar archivos
import subprocess  # para opcion "presionar enter para continuar"

CARPETA = "contactos/"  # Variable constante
EXTENSION = ".txt"  # Extension/formato de los archivos

# Agenda de contactos
class Contacto:  # nombre del molde de los objetos
    def __init__(self, nombre, telefono, categoria):
        self.nombre = nombre  # inicialización de características del objeto
        self.telefono = telefono  # inicialización de características del objeto
        self.categoria = categoria  # inicialización de características del objeto

# main
def app():  # Coordina el flujo principal de la agenda
    crear_directorio()  # revisa si la carpeta existe
    saludar_usuario()  # mensaje de bienvenida
    preguntar = True  # bandera
    while preguntar:
        mostrar_menu()
        match pedir_opcion_menu():
            case 1:
                agregar_contacto()
            case 2:
                editar_contacto()
            case 3:
                mostrar_contactos()
            case 4:
                buscar_contacto()
            case 5:
                eliminar_contacto()
            case 6:
                print("\nCerrando sesión...\n")
                preguntar = False
            case _:
                print("\nOpción inválida, intente de nuevo")
                enter_para_continuar()

# Abajo de def app() (aparte no adentro)
def crear_directorio():
    if not os.path.exists(CARPETA):
        os.makedirs(CARPETA)  # si no existe, la crea
    else:
        print("La carpeta ya existe")  # usarlo solo para verlo en la prueba, no hace falta ponerlo.

def mostrar_menu():
    print("""
          Menú de agenda:
          1) Agregar nuevo contacto
          2) Editar un contacto
          3) Mostrar los contactos
          4) Buscar un contacto
          5) Eliminar un contacto
          6) Cerrar sesión:""")

def pedir_opcion_menu():
    while True:
        opcion = input("Seleccione una opción: ").strip()  # elimina espacios accidentales / strip eliminar pasos accidentales al colocar un enter
        print("")  # espacio visual
        try:
            return int(opcion)
        except ValueError:
            print("Por favor, ingrese un número válido")
            enter_para_continuar()
            mostrar_menu()

def saludar_usuario():
    dibujar_linea_punteada()
    print("📱📲 Bienvenido/a a tu agenda de contactos 📞📙".center(45))
    dibujar_linea_punteada()

# --------------------------
# FUNCIONES DEL CRUD = MENU
# --------------------------

def agregar_contacto():
    print("\nComplete los datos para agregar el nuevo contacto: ")
    nombre = pedir_nombre("Nombre: ")
    if existe_contacto(nombre):
        print("Ya existe un contacto con ese nombre\n")
        enter_para_continuar()
        return
    
    telefono, categoria = pedir_datos_contacto()
    if telefono is None:
        print("\nOperación cancelada")
        enter_para_continuar()
        return
    
    nuevo_contacto = Contacto(nombre, telefono, categoria)
    guardar_contacto_en_archivo(nombre, nuevo_contacto)
    print("\nContacto creado correctamente")
    enter_para_continuar()

def editar_contacto():
    nomb = pedir_nombre("\nNombre del contacto a editar:\n")
    if not existe_contacto(nomb):
        print("Ese contacto no existe")
        enter_para_continuar()
        return
    
    contacto = obtener_datos_contacto(nomb)
    resultado = procesar_edicion(contacto)
    if resultado == "salir":
        enter_para_continuar()
        return
    
    nombre_final = nomb  # Aux guardo el nombre por si cambia
    if resultado == "cambio_nombre":
        if contacto.nombre != nomb and existe_contacto(contacto.nombre):
            print("Ya existe otro contacto con ese nombre")
            enter_para_continuar()
            return
        
        if contacto.nombre != nomb:  # verifica que no se pise a si mismo
            # rename (origen, destino)
            os.rename(ruta_contacto(nomb), ruta_contacto(contacto.nombre))
            nombre_final = contacto.nombre

    guardar_contacto_en_archivo(nombre_final, contacto)
    print("\nContacto editado correctamente\n")
    enter_para_continuar()

def mostrar_contactos():
    archivos_txt = sorted(
        archivo for archivo in os.listdir(CARPETA)
        if archivo.endswith(EXTENSION)
    )
    if not archivos_txt:
        print("No hay contactos registrados")
    else:
        print("\n CONTACTOS DE LA AGENDA ")
        dibujar_linea_punteada()
        for archivo in archivos_txt:
            nombre_sin_extension = archivo.removesuffix(EXTENSION)
            imprimir_archivo(nombre_sin_extension)
            dibujar_linea_punteada()
    enter_para_continuar()

def buscar_contacto():
    nombre = pedir_nombre("\nNombre del contacto a buscar: ")
    try:
        print("\nInformación del contacto:")
        imprimir_archivo(nombre)
    except FileNotFoundError:
        print("\nEl contacto no existe")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
    enter_para_continuar()

def eliminar_contacto():
    nombre = pedir_nombre("\nNombre del contacto a eliminar: ")
    try:
        os.remove(ruta_contacto(nombre))
        print("Contacto eliminado correctamente")
    except FileNotFoundError:
        print("\nNo existe este contacto")
    except PermissionError:
        print("No tiene permisos para eliminar ese contacto\n")
    enter_para_continuar()

# ----------------------------
# Funciones generales           "Bloque de las funciones generales"
# ----------------------------

def enter_para_continuar():
    input("\nPresione enter para continuar")
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

# ----------------------------
# Funciones secundarias
# ----------------------------

def ruta_contacto(nombre):
    return CARPETA + nombre + EXTENSION

def pedir_nombre(mensaje):
    caracteres_invalidos = '<>:"/\\|?*'
    while True:
        nombre = input(mensaje).strip().upper()
        if not nombre:
            print("El nombre no puede estar vacío")
            continue
        if any(caracter in nombre for caracter in caracteres_invalidos):
            print("El nombre contiene caracteres no válidos")
            print("Intente de nuevo")
            continue
        return nombre

def existe_contacto(nombre):  # agregar y editar
    return os.path.isfile(ruta_contacto(nombre))  # devuelve True o False

def pedir_datos_contacto():  # agregar
    telefono = pedir_tel("Teléfono (10 dígitos): ")
    if telefono is None:
        return None, None
    categoria = pedir_categoria()
    return telefono, categoria

def guardar_contacto_en_archivo(nombre_archivo, contacto):  # agregar, editar ## donde voy a guardar, que voy a guardar
    with open(ruta_contacto(nombre_archivo), "w", encoding="utf-8") as archivo:  ## el with open abre la ruta del archivo y el nombre del archivo
        archivo.write(f"Nombre: {contacto.nombre}\n")
        archivo.write(f"Teléfono: {contacto.telefono}\n")
        archivo.write(f"Categoría: {contacto.categoria}\n")

def obtener_datos_contacto(nombre_archivo):
    datos = {}
    with open(ruta_contacto(nombre_archivo), "r", encoding="utf-8") as archivo:
        for linea in archivo:
            if ":" in linea:
                clave, valor = linea.split(":", 1)
                datos[clave.strip().lower()] = valor.strip()
    return Contacto(
        datos.get("nombre", nombre_archivo),
        datos.get("teléfono", datos.get("telefono", "")),
        datos.get("categoría", datos.get("categoria", ""))
    )

def procesar_edicion(contacto):  # secund editar
    mostrar_menu_edicion(contacto)
    opcion = pedir_opcion_editar()
    match opcion:
        case "1":
            contacto.nombre = pedir_nombre("Ingrese nuevo nombre: ")
            return "cambio_nombre"
        case "2":
            nuevo_tel = pedir_tel("Ingrese nuevo teléfono: ")
            if nuevo_tel is None:  # el usuario puso 0 o cancelación
                print("\nEdición cancelada")
                return "salir"
            contacto.telefono = nuevo_tel
            return "cambio_telefono"
        case "3":
            contacto.categoria = pedir_categoria()
            return "cambio_categoria"
        case "4":
            print("Regresando al menú anterior sin realizar cambios")
            return "salir"
        case _:
            print("Opción inválida. No se realizaron cambios")
            return "salir"

def imprimir_archivo(nombre_archivo):  # secundaria mostrar, buscar
    with open(ruta_contacto(nombre_archivo), "r", encoding="utf-8") as archivo:
        for linea in archivo:
            print(linea.rstrip())

# Indentación en Python es fundamental

# ------------------------------------
# Funciones secundarias de secundarias
# ------------------------------------

def pedir_tel(mensaje_input):  # secund pedir datos contacto y procesar edición
    while True:
        telef = input(mensaje_input).strip()
        if telef == "0":
            return None  # Avisa que canceló
        if telef.isdigit() and len(telef) == 10:  # Comprueba que todos los caracteres sean numéricos
            return telef
        print("Error. Ingrese 10 dígitos")
        print("(Escriba '0' para cancelar)")

def pedir_categoria():  # secund pedir datos contacto y procesar edición
    while True:
        categoria = input("Categoría: ").strip().capitalize()
        if categoria:
            return categoria
        print("La categoría no puede estar vacía")

def mostrar_menu_edicion(contacto):  # secund procesar edición
    print(f"""
        Menú de edición:
        1) Editar Nombre: {contacto.nombre}
        2) Editar Teléfono: {contacto.telefono}
        3) Editar Categoría: {contacto.categoria}
        4) Volver al menú anterior""")

def pedir_opcion_editar():  # secund procesar edición
    while True:
        opcion = input("\tSeleccione una opción: ").strip()
        if opcion in ["1", "2", "3", "4"]:
            return opcion
        print("Error. Seleccione una opción del 1 al 4")

def dibujar_linea_punteada():  # Funciones generales
    print("-" * 50)

if __name__ == "__main__":
    app()
