from django.db import models

# Create your models here.
class Tbl_Employee(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=30, null=False)
    password = models.CharField(max_length=100, null=False)
    email = models.EmailField(unique=True, null=False)
    address = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='employee_pictures/', blank=True, null=True)

class Meta:
    db_table = 'tbl_employee'
 