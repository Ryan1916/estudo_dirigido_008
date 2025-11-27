from django.urls import path
from .views import ItemListCreateView

urlpatterns = [
    path('itens/', ItemListCreateView.as_view(), name='itens'),
]
