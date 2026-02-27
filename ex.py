# Actividad 16
cumpleanos = {
    "Ada Lovelace": "10/12/1815",
    "Guido Van Rossum": "31/01/1956",
    "Ken Thompson": "04/02/1943",
    "James Gosling": "19/05/1955",
    "Niklaus Wirth": "15/02/1934"
}

print("Nombres disponibles:")
print("Ada Lovelace")
print("Guido Van Rossum")
print("Ken Thompson")
print("James Gosling")
print("Niklaus Wirth")

nombre = input("Escribe un nombre: ")

if nombre in cumpleanos:
    print("Su cumpleaños es", cumpleanos[nombre])
else:
    print("No está en el diccionario")



# Actividad 17

def contar_palabras(cadena):
    palabras = cadena.split()
    diccionario = {}

    for palabra in palabras:
        if palabra in diccionario:
            diccionario[palabra] += 1
        else:
            diccionario[palabra] = 1

    return diccionario


texto = "qué tema y qué ejercicio estás haciendo"

resultado = contar_palabras(texto)
print(resultado)