from django.db import models

# Create your models here.

class Dish(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    veg = models.BooleanField(default=True)
    tags = models.CharField(max_length=100, blank=True)
    about = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)


    class Meta:
        verbose_name="Dish"
        verbose_name_plural = "Dishes"

    def __str__(self):
        return self.name

class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    dish = models.ForeignKey(Dish, on_delete=models.PROTECT)  # protect wont delete old feild, CASCADE delete old feild
    quantity = models.PositiveIntegerField()
    parcel = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    

    def total(self):
        return self.quantity * self.dish.price

    def __str__(self):
        return f"Order by {self.customer_name} for {self.dish.name} = {self.quantity}"
    
