from django.db import models

# Create your models here.
from django.db import models


class Client(models.Model):
    externalId = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    lastContactDate = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.externalId} - {self.email}"

    def updateContactDate(self, newDate):
        self.lastContactDate = newDate
        self.save()


class Order(models.Model):
    STATUS_CHOICES = [
        ("NEW", "New"),
        ("TRANSLATED", "Translated"),
        ("PAID", "Paid")
    ]

    orderNumber = models.CharField(max_length=100, unique=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="orders")
    netPriceEur = models.DecimalField(max_digits=10, decimal_places=2)
    grossPriceEur = models.DecimalField(max_digits=10, decimal_places=2)
    netPricePln = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    grossPricePln = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="NEW")
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.orderNumber

    def calculatePln(self, exchangeRate):
        if self.netPriceEur and exchangeRate:
            self.netPricePln = self.netPriceEur * exchangeRate
            self.grossPricePln = self.grossPriceEur * exchangeRate
            self.save()