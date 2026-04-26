from django.db import models

class StudentModel(models.Model):

    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    admission_date=models.DateField()
    email = models.EmailField()


    def _str_(self):
        return f'{self.name}'

class ProductModel(models.Model):
    PRODUCT_CATEGORY = [
        ('electric','electric'),
        ('cloth','cloth'),
        ('food','food'),
    ]
    name= models.CharField(max_length=200, null=True)
    product_type = models.CharField(choices=PRODUCT_CATEGORY,max_length=200, null=True)
    product_price = models.FloatField(null=True)
    description = models.TextField(null=True)
    qty = models.PositiveIntegerField(null = True)
    image = models.ImageField(upload_to='media/product_img',null=True,blank=True)

    def __str__(self):
        return f'(self.name)'