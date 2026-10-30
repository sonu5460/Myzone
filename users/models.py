from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator

# Create your models here.

class profilemodel(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    image=models.ImageField(default='Default.jpg', upload_to='profile_pic',
                           validators=[FileExtensionValidator(['png','jpg','jpeg'])] )
    def __str__(self):
        return self.user.username