from ej1_aux import cedula
from entidades import Persona, Conjunto, Asignacion
from test_entidades import test_persona_normaliza_documento_al_construirse, test_persona_genera_id_uuid_unico, test_persona_inicia_sin_asignaciones, test_conjunto_guarda_sus_atributos, test_asignacion_guarda_persona_y_conjunto, test_asignacion_rechaza_rol_fuera_de_la_lista_cerrada
"""

a= "1.032.456.789"
b="1032456789"
c= "              1032456789            "
d= "   0001032456789       "
e = "0001032456789"
f = "1032456780"

x=  f.strip().replace(".", "").lstrip("0")
print(x)
print(x == "1032456780")
print("--------------------------------")

# Intento de Automatizacion


for i in [a,b,c,d,e]:

    if cedula(i) == "1032456789":
        print(f"{i}: True")
    else:
        print(f"{i}: False")
    # print(cedula(i))


if cedula(f) == "1032456780":
    print("True F")

"""

#Objetos para pruebas
## Persona
