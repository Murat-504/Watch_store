from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100) 
    description = models.TextField(blank=True)  
    created_at = models.DateTimeField(auto_now_add=True) 

    def str(self):
        return self.name

class Watch(models.Model):
    BRAND_CHOICES = [
        ('rolex', 'Rolex'),
        ('omega', 'Omega'),
        ('casio', 'Casio'),
        ('seiko', 'Seiko'),
        ('other', 'Другое'),
    ]
    
    name = models.CharField(max_length=200) 
    description = models.TextField()  
    price = models.DecimalField(max_digits=10, decimal_places=2)  
    brand = models.CharField(max_length=50, choices=BRAND_CHOICES, default='other')
    image = models.ImageField(upload_to='watches/', blank=True, null=True)  
    is_available = models.BooleanField(default=True)  
    category = models.ForeignKey(Category, on_delete=models.CASCADE)  
    owner = models.ForeignKey(User, on_delete=models.CASCADE) 
    created_at = models.DateTimeField(auto_now_add=True)  
    
    def str(self):
        return self.name