from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate, login
from django.http import JsonResponse

# Create your views here.
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from .models import Unidade, Sala, Status, Bem, Categoria
from .serializers import (
    UnidadeSerializer,
    SalaSerializer,
    StatusSerializer,
    BemSerializer,
    CategoriaSerializer

)
def home(request):
   
    return HttpResponse("Bem-vindo ao sistema de inventário de bens!")



class UnidadeListCreate(generics.ListCreateAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]
    
@extend_schema(
 tags=["Unidades"],
 summary="Lista e cria Unidades",
 description="Endpoint para listagem e criação de unidades."
)    
class UnidadeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]
  
class SalaListCreate(generics.ListCreateAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@extend_schema(
    tags=["Salas"],
    summary="Detalhe, atualização e exclusão de salas",
    description="Endpoint para manipulação individual de uma sala."
)
class SalaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer
    permission_classes = [IsAuthenticated]    

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

class StatusListCreate(generics.ListCreateAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@extend_schema(
    tags=["Status"],
    summary="Detalhe, atualização e exclusão de status",
    description="Endpoint para manipulação individual de um status de bem."
)
class StatusDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [IsAuthenticated]    

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@extend_schema(
 tags=["Bens"],
 summary="Lista e cria bens",
 description="Endpoint para listagem e criação de bens patrimoniais."
)
class BemListCreate(generics.ListCreateAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer
    
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

class BemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@extend_schema(
 tags=["Categorias"],
 summary="Lista e cria categorias",
 description="Endpoint para listagem e criação de categorias."
)

class CategoriaListCreate(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@extend_schema(
    tags=["Categorias"],
    summary="Detalhe, atualização e exclusão de categorias",
    description="Endpoint para manipulação individual de uma categoria."
)
class CategoriaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAuthenticated]  

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

@api_view(["POST"])
@permission_classes([AllowAny])
def api_login(request):
    
    # 1. Obter dados da requisição
    # Usamos request.data (do DRF) para obter o corpo JSON
    username = request.data.get("username")
    password = request.data.get("password")

    # 2. TENTAR AUTENTICAR O USUÁRIO (Definindo a variável 'user')
    user = authenticate(request, username=username, password=password)
    
    # 3. VERIFICAR RESULTADO
    if user is None:
        # Falha na autenticação (Credenciais inválidas)
        return JsonResponse({"detail": "Credenciais inválidas"}, status=400) 
        
    # 4. SUCESSO: Realiza o login de sessão
    login(request, user)
    
    return JsonResponse({"detail": "Login realizado com sucesso"}, status=200)
