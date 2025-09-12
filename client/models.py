from django.db import models

# Create your models here.
class products(models.Model):
    products_image=models.ImageField(upload_to="products")
    products_name=models.CharField(max_length=60)
    