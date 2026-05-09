from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=122)
    email=models.CharField(max_length=122)
    message=models.TextField()
    def __str__(self):
       return self.name
class Product(models.Model):
    CATEGORY_CHOICES = [
        ('icecream', 'Ice Cream'),
        ('shake', 'Shake'),
        ('family', 'Family'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.name