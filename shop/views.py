from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import Category, Watch
from .serializers import (
    RegisterSerializer, UserSerializer, 
    CategorySerializer, WatchSerializer, CreateWatchSerializer
)

# API для пользователей
class UserViewSet(viewsets.ViewSet):
    
    # Регистрация нового пользователя
    def create(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # Создаем токен
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserSerializer(user).data,
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # Вход в систему
    @action(detail=False, methods=['post'])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user:
                # Создаем токен
                refresh = RefreshToken.for_user(user)
                return Response({
                    'user': UserSerializer(user).data,
                    'access': str(refresh.access_token),
                    'refresh': str(refresh)
                })
        
        return Response({'error': 'Неправильные данные'}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def profile(self, request):
        return Response(UserSerializer(request.user).data)

# API для категорий
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAdminUser]
        return [permission() for permission in permission_classes]

# API для часов
class WatchViewSet(viewsets.ModelViewSet):
    queryset = Watch.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return CreateWatchSerializer
        return WatchSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    def get_queryset(self):
        queryset = Watch.objects.all()
        if not self.request.user.is_authenticated:
            queryset = queryset.filter(is_available=True)
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    def perform_update(self, serializer):
        watch = self.get_object()
        if watch.owner != self.request.user and not self.request.user.is_staff:
            return Response({'error': 'Можете изменять только свои часы'}, 
                          status=status.HTTP_403_FORBIDDEN)
        serializer.save()
    
    def perform_destroy(self, instance):
        if instance.owner != self.request.user and not self.request.user.is_staff:
            return Response({'error': 'Можете удалять только свои часы'}, 
                          status=status.HTTP_403_FORBIDDEN)
        instance.delete()
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_watches(self, request):
        watches = Watch.objects.filter(owner=request.user)
        serializer = self.get_serializer(watches, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        query = request.query_params.get('q', '')
        if query:
            watches = Watch.objects.filter(name__icontains=query, is_available=True)
            serializer = self.get_serializer(watches, many=True)
            return Response(serializer.data)
        return Response([])