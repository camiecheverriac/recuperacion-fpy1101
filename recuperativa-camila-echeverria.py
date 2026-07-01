#1 funcion para el descuento

def calcular_descuento(subtotal): #funcion para calcular el descuento
    if subtotal >= 50000: #si el subtotal es mayor o igual a 50mil aplicara el descuento(true), si no no lo aplicara y sera un False
        return subtotal * 0.10 #true
    else:
        return 0 #false
    
#2 funcion para motrar el resultado

def motrar_resultado(nombre_producto, subtotal, descuento, total): #deje aca los parametros para ahorrar tiempo
    print("***Resumen de ventas***")
    print(f"Producto: {nombre_producto}")
    print(f"Subtotal: {subtotal}")
    print(f"Descuento: {descuento}")
    print(f"Total a pagar: {descuento}")

#entrada

nombre_producto= input("Ingrese el nombre del producto: ") #pedimos el nombre del producto por pantalla

#proceso

while nombre_producto.strip() == "": #validamos que el nombre no este vacio y que no tenga espacios
    print("Error. El nombre no puede estar vacio ni tener espacios")
    nombre_producto=input("Ingrese el nombre del producto: ") #pedimos el nombre del producto por pantalla

precio_valido= False #comezarlo en false
precio_unitario= 0 #comenzarlo en 0 porque no hay productos registrados al principio

while precio_valido == False: #esto se repetira hasta que el precio que se ingrese sea el correcto
    try: #validamos los errores que pueden exitir al ingresar el valor
        precio_unitario=int(input("Ingrese el precio unitario del producto: $ "))
        if precio_unitario > 0: #si el precio unitario es mayor a 0, el precio es verdadero, si es menor es falso porque no habria nada
            precio_valido = True
        else:
            precio_valido = False
    except ValueError:
        print("Error. Debe ingresar solo numeros enteros como precio unitario")

cantidad_valida = False #comenzarlo siempre en false
cantidad_comprada = 0 #la cantidad empieza en 0 porque no debiera haber nada

while cantidad_valida ==  False: #esto se repetira hasta que la cantidad que se ingrese sea el correcta
    try:
        cantidad_comprada = int(input("Ingrese la cantidad de productos comprada: ")) #pedimos la cantidad como numero entero
        if cantidad_comprada > 0: #si la cantidad es mayor a 0 la condicion se vuelve verdadera, si no se vuelve falsa
            cantidad_valida = True
        else:
            cantidad_valida = False #si la condicion no se cumple es falsa y muestra el mensaje de error...debe ser mayor a 0
            print("Error. La cantidad debe ser mayor a 0")
    except ValueError: #si se ingresa otra cosa que no sea numero entero dara error, pero el programa no se caera
            print("Error. La cantidad comprada debe ser un numero entero")
    
    subtotal = precio_unitario * cantidad_comprada #para calcular el subtotal debe multiplicar el precio unitario con la cantidad comprada

    descuento = calcular_descuento(subtotal) 

    total_pagar = subtotal - descuento

    #salida

    motrar_resultado(nombre_producto, subtotal, descuento, total_pagar)

continuar=input("Desea realizar otra venta? (s/n)?: ")

print("Programa finalizado")
    
