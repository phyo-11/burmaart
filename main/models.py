from django.db import models

class Product(models.Model):
    name = models.CharField()
    description = models.TextField()
    price = models.DecimalField()
    width = models.CharField(default='0')
    height = models.CharField(default='0')
    image = models.ImageField(upload_to="images")
    created_at = models.DateTimeField(auto_now_add=True)
    is_sold = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Order(models.Model):
    full_name = models.CharField()
    email = models.EmailField()
    phone_number = models.CharField()
    shipping_address = models.TextField()
    total_amount = models.DecimalField()

    def __str__(self):
        return f"Order {self.id} - {self.full_name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField()

    def __str__(self):
        return self.product.name
