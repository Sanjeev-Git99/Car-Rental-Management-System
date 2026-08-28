from django.db import models
from django.contrib.auth.models import User

class car(models.Model):
    car = models.TextField()
    car_model = models.TextField()
    car_No = models.TextField()
    year = models.TextField()
    seater = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    
    def __str__(self):
        return self.car

class Bookcar(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Start_date = models.DateField(auto_now_add=False)
    end_date = models.DateField(auto_now_add=False)
    pickup_location = models.TextField()
    drop_location = models.TextField()
    seater = models.TextField()
    car_info = models.TextField()
    pay_info = models.TextField()
    status = models.TextField(default='pending')
    
    def __str__(self):
        return f"{self.user.username} from {self.Start_date} to {self.end_date}"

class allotcar(models.Model):
    Book = models.ForeignKey(Bookcar, on_delete=models.CASCADE)
    car = models.ForeignKey(car, on_delete=models.CASCADE)

class profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    Full_Name = models.TextField()
    Number = models.TextField()
    Address = models.TextField()
    driving_L_No = models.TextField()
