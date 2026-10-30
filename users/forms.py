from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import profilemodel
from django.core.exceptions import ValidationError

#custom signUp form
class SignUP(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']


    def __init__(self, *args, **kwargs):
        super(SignUP,self).__init__(*args,**kwargs,)

        for fieldname in ['username','email','password1','password2']:
            self.fields[fieldname].help_text=None


        self.fields['email'].required = True

        self.fields['email'].label = "Email"

    def clean_email(self):
        email=self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("This email adress is already exists")
        return email



# profile edit form
class profileUpdateForm(forms.ModelForm):
    class Meta:
        model=profilemodel
        fields=['image',]


#user information edit form
class userUpdateform(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email']
    def __init__(self, *args, **kwargs):
        super(userUpdateform,self).__init__(*args,**kwargs,)

        for fieldname in ['username','email',]:
            self.fields[fieldname].help_text=None