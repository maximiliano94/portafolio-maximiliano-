nombre="Maximiliano Jara"
objetivo="Desarrollador Full Stack"
lenguaje="Python"
framework="Flask"
aprendiendo=True
horas_estudio = 1
print(f"Hola, mi nombre es {nombre}")
print(f"Mi objetivo es convertirme en un {objetivo}.")
print("Actualmente estudio", lenguaje)
if aprendiendo:
    print("Actualmente estoy estudiando programación")
else:
    print("Actualmente no estoy estudiando")


if horas_estudio >= 2:
    print("Meta cumplida")
else:
    print("Sigue practicando")