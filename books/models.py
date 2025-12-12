from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Book(models.Model):
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=100)
    author = models.ForeignKey('Author', on_delete=models.CASCADE)
    price = models.DecimalField(decimal_places=4, max_digits=10)
    description = models.TextField()
    published_year = models.IntegerField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated_at', '-created_at']


    def __str__(self):
        return f"{self.title} By {self.author.name}"



class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    bio = models.TextField()
    dob = models.DateField(verbose_name='Date of Birth')
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated_at', '-created_at']

    def __str__(self):
        return f"{self.name}  ||  {self.email}"