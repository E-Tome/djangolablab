from django.db import models

# Create your models here.
class Book(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=70)
    category = models.CharField(max_length=70, default='None')
    year = models.IntegerField()
    author = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    synopsis = models.TextField()

    def __str__(self):
        return self.title