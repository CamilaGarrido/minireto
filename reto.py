"""Puedes elegir 4 porciones en total de los siguientes recursos: agua, comida
Objetivo:Crear variables de cada recurso que guarden la cantidad 
"""

comida=3
agua=1

print(agua, comida)

"""Recoleta elementos utiles
objetivo crear una lista y acceder a elementos en el orden seleccionado
desafio organizar la mochila y mostrar primero/ultimo objeto, solo 4 elementos 

mochila

pasta dental
repelente
linterna 
piedra
madera
cuerda

obligatoriamente debes llevar una botella """

mochila=["repelente", "linterna", "madera", "cuerda", "brujula"]
mapa={
    "norte": "cueva",
    "sur": "playa",
    "este": "acantilado",
    "oeste": "selva"
}

cantidad= len(mochila)
print(mochila[0],mochila[-1])
mochila.append("botella")
print("Cantidad de elementos en la mochila:", cantidad)

mochila.append("brujula")


"""Mini reto2 el mapa escodido
crear relaciones clave-valor 

"norte": "cueva",
"sur": "playa",
"este": "acantilado",
"oeste": "selva" """

"""Momento critico
 cononiendo el mapa de la isla, antes de avanzar quieres cambiar algun objeto o recurso """


"""reto decide si puedes cruzar el acantilado"""

mochila =["piedra", "botella","madera","cuerda","linterna"]
if "cuerda" in mochila and "madera" in mochila:
    print("Puedes cruzar el acantilado")
else:
    print("No puedes cruzar el acantilado")


    """"Crear relaciones clave-valor (crear un diccionario en python "mapa")
    
    Debes mostrar en pantalla los lugares del mapa en el orden necesario que debe cruzar para salir de la isla!

    dirigirse primeros al norte,
    luego al oeste,
    luego al este,
    y el rescate lo espera en el sur!

    Guardar el mapa en la mochila 

    """