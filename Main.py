from Tienda_nose import *

prod1=Producto ("Maruchan", 16, 100)

cat1 = Categoria("Alimentos")

list1 = [prod1]

for a in list1:
    cat1.agregar_producto(a)


print(cat1.lista_productos[0].precio)
cat1.valor_total_categoria()

