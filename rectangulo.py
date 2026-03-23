#Damian Ortega - 2024-06-15 
# 1. DEFINICIÓN DE LA FUNCIÓN
# 'base' y 'altura' son los PARÁMETROS de entrada (los datos que la función necesita)
def calcular_area_rectangulo(base, altura):
    # 2. CUERPO DE LA FUNCIÓN (Procesamiento)
    area = base * altura
    
    # 3. USO DE RETURN
    # Enviamos el resultado de vuelta al programa principal
    return area

# --- INICIO DEL PROGRAMA PRINCIPAL ---
print("BIENVENIDO AL CALCULADOR DE ÁREAS")

# 4. ENTRADA DE DATOS
# Solicitamos los datos al usuario y los convertimos a decimales (float)
dato_base = float(input("Por favor, ingrese la base: "))
dato_altura = float(input("Por favor, ingrese la altura: "))

# 5. LLAMADA A LA FUNCIÓN
# Aquí "invocamos" a la función pasándole los datos ingresados
# El valor que devuelve el 'return' se guarda en la variable 'resultado'
resultado = calcular_area_rectangulo(dato_base, dato_altura)

# 6. MOSTRAR EL RESULTADO
print(f"El resultado del área es: {resultado}")
