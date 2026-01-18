
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny


class UnidadeListCreateView(generics.ListCreateAPIView):
    
    queryset = Unidade.objects.all() 
    serializer_class = UnidadeSerializer
    
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]
