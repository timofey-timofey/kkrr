from django.db import models

class Status (models.Model):
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.status

class Client (models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=11)

    def __str__(self):
        return self.name

class Tovar (models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Zakaz (models.Model):
    tovar = models.ForeignKey(Tovar, on_delete=models.CASCADE)
    client= models.ForeignKey(Client, on_delete=models.CASCADE)
    date_zakaza = models.DateField()

    def __str__(self):
        return f"Заказ {self.id}"

class StatusHistory(models.Model):
    zakaz = models.ForeignKey(Zakaz, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    status_date = models.DateField(auto_now_add=True)

