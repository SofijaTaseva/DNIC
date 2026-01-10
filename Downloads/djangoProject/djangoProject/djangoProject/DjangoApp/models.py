from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class Chef(models.Model):
    name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField()
    image = models.ImageField(blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name + " " + self.last_name

    class Meta:
        verbose_name = "Master Chef"
        verbose_name_plural = "Master Chefs"


class Apprentice(models.Model):
    name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    index = models.IntegerField()

    def __str__(self):
        return self.name + " " + self.last_name

    class Meta:
        verbose_name = "Apprentice"
        verbose_name_plural = "Apprentices"


class CookingClass(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(blank=True, null=True)
    chef = models.ForeignKey(Chef, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Cooking Class"
        verbose_name_plural = "Cooking Classes"


class Enrollment(models.Model):
    apprentice = models.ForeignKey(Apprentice, on_delete=models.CASCADE)
    cooking_class = models.ForeignKey(CookingClass, on_delete=models.CASCADE)

    def __str__(self):
        return self.apprentice.name + " - " + self.cooking_class.name

    class Meta:
        verbose_name = "Class Enrollment"
        verbose_name_plural = "Class Enrollments"
