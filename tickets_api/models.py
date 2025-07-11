from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token # Import Token model for token authentication
from django.conf import settings
from django.contrib.auth.models import User



class Movie(models.Model):
    hall=models.CharField(max_length=10)
    movie=models.CharField(max_length=100)
    date=models.DateField(max_length=10)



class Guest(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(max_length=100, unique=True)
    mobile = models.CharField(max_length=15, unique=True)

class Reservation(models.Model):
    guest = models.ForeignKey(Guest, related_name='reservation',on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, related_name='reservation',on_delete=models.CASCADE)


class post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    body=models.TextField()








# Signal to create a token when a new user is created
# This signal listens for the post_save event on the User model and creates a token for the
@receiver(post_save,sender=settings.AUTH_USER_MODEL)
def TokenCreate(sender,instance,created,**kwargs):
    if created :
        Token.objects.create(user=instance)












# Create your models here.
