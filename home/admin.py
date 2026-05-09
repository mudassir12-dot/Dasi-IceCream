from django.contrib import admin
from home.models import Contact

admin.site.register(Contact)
from .models import Product

admin.site.register(Product)
# Register your models here.
