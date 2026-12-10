from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        ordering = ["name"] 

    def __str__(self):
        return self.name


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50 , unique=True)
    position = models.PositiveIntegerField(default=0)

    class Meta:verbose_name_plural= "Categories"
    ordering= ["position" ,"name"]

    def __str__(self):
        return self.name



    
class Dish(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    veg = models.BooleanField(default=True)
    # old_tags = models.CharField(max_length=100, blank=True)
    tags= models.ManyToManyField(Tag, blank=True, related_name="dishes")
    about = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    photo = models.ImageField(upload_to="dishes/", blank=True, null=True) #we neew pillow library
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="dishes",null=True,blank=True)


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



    
