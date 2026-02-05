from Tienda_nose import *

prod1=Producto ("Maruchan", 16, 100)

cat1 = Categoria("Alimentos")

cat1.agregar_producto(prod1)

print(cat1.lista_productos)

