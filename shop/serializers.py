# serializers.py - конвертируем данные между JSON и Python объектами

from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Watch

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at']

class WatchSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_display = serializers.CharField(source='get_brand_display', read_only=True)
    
    class Meta:
        model = Watch
        fields = ['id', 'name', 'description', 'price', 'brand', 'brand_display', 
                 'image', 'is_available', 'category', 'category_name', 'owner', 'created_at']
        read_only_fields = ['owner']

class CreateWatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Watch
        fields = ['name', 'description', 'price', 'brand', 'image', 'is_available', 'category']