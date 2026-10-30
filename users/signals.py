from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import profilemodel
import os

# signals code to create a users profile
@receiver(post_save,sender=User)
def create_Profile(sender,instance,created,*args ,**kwargs):
    if created:
        profilemodel.objects.create(user=instance)

@receiver(post_save,sender=User)
def save_profile(sender,instance,*args,**kwargs):
    instance.profilemodel.save()

# To delet old profile image
@receiver(pre_save, sender=profilemodel)
def delete_old_profile_image(sender, instance, **kwargs):

    if not instance.pk:
        return

    try:
        old_instance = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        return

    old_image = old_instance.image
    new_image = instance.image

    if not old_image or old_image == new_image:
        return

    # Default image ko delete nahi karna
    if os.path.basename(old_image.name) == 'Default.jpg':
        return

    # Purani image delete karna
    old_image.delete(save=False)