from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
# Create your models here.
class Car (models.Model):
    brand_name=models.CharField(max_length=80,null=False)
    model_year=models.IntegerField(max_length=4,null=False)
    def __str__(self):
        return f'{self.brand_name} {self.model_year}'
    class Meta:
        db_table='car'

class Seller(models.Model):
    seller_name=models.CharField(max_length=80,null=False)
    selling_price=models.IntegerField(validators=[
        MaxValueValidator(900000),
        MinValueValidator(1000)
    ])
    is_available=models.BooleanField(default=False)
    car= models.ForeignKey(Car,on_delete=models.CASCADE,related_name='cars_sold')

    def __str__(self):
            return f'{self.seller_name}'
    
    class Meta:
        db_table = 'sellers'



