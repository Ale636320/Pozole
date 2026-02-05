class Producto():
    def __init__(self, nom, prec, stok):
        self.nombre=nom
        self.precio=prec
        self.stock=stok
        
    def aplicar_descuento(self, porcentaje):
        self.precio*=(1-porcentaje)
        print(f"el nuevo precio es {self.precio} - Tienda_nose.py:9")
        
    def actualizar_stock(self, cantidad):
        
        if (self.stock+cantidad)<0:
            print("no puedes tener stock negativo - Tienda_nose.py:14")
        else:
            self.stock+=cantidad
            print (f"la nueva cantidad es {self.stock} - Tienda_nose.py:17")

class Categoria():

    def __init__(self,catego):
        self.nombre_categoria = catego
        self.lista_productos = []

    def agregar_producto(self,producto):

        self.lista_productos.append(producto)

        print(f"el producto {producto.nombre} se agrego a la lista - Tienda_nose.py:29")
    
    def valor_total_categoria(self):
        suma = 0

        for b in self.lista_producta:
            suma+=b.precio
        print(f"el valor total de la categorias es {suma} - Tienda_nose.py:36")