from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CategoryViewSet, WatchViewSet

router = DefaultRouter()
router.register('users', UserViewSet, basename='user')
router.register('categories', CategoryViewSet)
router.register('watches', WatchViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]