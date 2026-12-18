from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    customer_id=models.IntegerField()
    customer_name=models.CharField(max_length=100)
    items=models.IntegerField()
    date=models.DateField()
    price=models.FloatField()
    rating=models.FloatField()

class swiggyAdmin(admin.ModelAdmin):
    list_display=('customer_id','customer_name','items','date','price','rating')