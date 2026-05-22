#CODIGO PROBLEMA 2 FASE 5 
#NOMBRE:DUBER ARLEY JIMENEZ ROJAS
#GRUPO 213022_748
#AUTORIA PROPIA 

menu_resturante=[
  ["Hamburguesa clasica","Platos fuertes",18000],
  ["Papas fritas","Acompañamientos",12000],
  ["Pizza Personal","Comida",10000],
  ["Limonada","Bebida",9000],
  ["Ensalda de frutas","Ensalda",8000],
  ["Picada de carne","Platos fuertes",25000]
]

def calcular_precio_final(precio_base):

  if precio_base>10000:

    descuento = precio_base * 0.15
    precio_final = precio_base - descuento
  else:
    precio_final = precio_base

  return precio_final

print("Menu del resturante:")

for producto in menu_resturante:
  
  nombre=producto[0]
  categoria=producto[1]
  precio_base=producto[2]

  precio_final=calcular_precio_final(precio_base)

  print("Producto:",nombre)
  print("Categoria:",categoria)
  print("precio base$",precio_base)
  print("Precio final$:",precio_final)

