from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    price = models.PositiveBigIntegerField(default=0, null=False)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_date = models.DateField(auto_now_add=True)
    update_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.name