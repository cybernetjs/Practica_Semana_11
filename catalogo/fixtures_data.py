import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tiendaproject.settings')
django.setup()

from catalogo.models import Producto

productos = [
    {'nombre': 'Laptop HP 15', 'descripcion': 'Laptop Intel Core i5, 8GB RAM, 512GB SSD', 'precio': 2499.90, 'stock': 15, 'disponible': True},
    {'nombre': 'Mouse Inalámbrico Logitech', 'descripcion': 'Mouse ergonómico con receptor USB nano', 'precio': 89.90, 'stock': 40, 'disponible': True},
    {'nombre': 'Teclado Mecánico RGB', 'descripcion': 'Teclado mecánico gaming switches blue', 'precio': 349.00, 'stock': 20, 'disponible': True},
    {'nombre': 'Monitor LG 24"', 'descripcion': 'Monitor Full HD IPS 75Hz con HDMI', 'precio': 799.00, 'stock': 8, 'disponible': True},
    {'nombre': 'Auriculares Sony WH-1000XM4', 'descripcion': 'Auriculares inalámbricos con cancelación de ruido', 'precio': 1199.00, 'stock': 12, 'disponible': True},
    {'nombre': 'Webcam Logitech C920', 'descripcion': 'Cámara web Full HD 1080p con micrófono', 'precio': 299.90, 'stock': 25, 'disponible': True},
    {'nombre': 'Disco Duro Externo 1TB', 'descripcion': 'HDD portátil USB 3.0 Western Digital', 'precio': 249.00, 'stock': 30, 'disponible': True},
    {'nombre': 'Hub USB-C 7 en 1', 'descripcion': 'Concentrador multipuerto HDMI, USB, SD, lector', 'precio': 149.90, 'stock': 35, 'disponible': True},
    {'nombre': 'Silla Gamer Pro', 'descripcion': 'Silla ergonómica con soporte lumbar ajustable', 'precio': 1850.00, 'stock': 5, 'disponible': True},
    {'nombre': 'Impresora Epson L3250', 'descripcion': 'Impresora multifuncional sistema continuo WiFi', 'precio': 699.00, 'stock': 0, 'disponible': False},
]

for data in productos:
    p, creado = Producto.objects.get_or_create(nombre=data['nombre'], defaults=data)
    estado = 'Creado' if creado else 'Ya existía'
    print(f'{estado}: {p.nombre}')

print(f'\nTotal en BD: {Producto.objects.count()} productos')
print(f'Disponibles: {Producto.objects.filter(disponible=True).count()}')
print(f'No disponibles: {Producto.objects.filter(disponible=False).count()}')

print('\n--- Consultas ORM ---')
print('objects.all():', list(Producto.objects.all().values_list('nombre', flat=True)))
print('filter(precio__lt=300):', list(Producto.objects.filter(precio__lt=300).values_list('nombre', flat=True)))
