from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from .models import Producto


def home(request):
    total_productos = Producto.objects.filter(disponible=True).count()
    contexto = {
        'titulo': 'Bienvenido a la Tienda',
        'total_productos': total_productos,
    }
    return render(request, 'catalogo/home.html', contexto)


def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'catalogo/detalle.html', {'producto': producto})


class ProductoListView(ListView):
    model = Producto
    template_name = 'catalogo/catalogo.html'
    context_object_name = 'productos'
    paginate_by = 10

    def get_queryset(self):
        return Producto.objects.filter(disponible=True)

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['titulo_pagina'] = 'Catálogo de Productos'
        contexto['total'] = self.get_queryset().count()
        return contexto
