# Ex02 Django ORM Web Application
## Date: 16/12/2026
## Reg no:26012354

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
admin.py

from django.contrib import admin
from .models import swiggy,swiggyAdmin
admin.site.register(swiggy,swiggyAdmin)

models.py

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


## OUTPUT

<img width="957" height="703" alt="Screenshot 2026-12-17 212117" src="https://github.com/user-attachments/assets/269a7416-95ae-4400-a1e6-75251a6cd846" />


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
