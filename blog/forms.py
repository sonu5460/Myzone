from django import forms
from .models import postmodel,Comment


class postmodelform(forms.ModelForm):
   content=forms.CharField(widget=forms.Textarea(attrs={'rows':3}) )
   class Meta:
       model=postmodel
       fields=['title','content',]

class postupdateform(forms.ModelForm):
    class Meta:
        model=postmodel
        fields=['title','content']

class postCommentform(forms.ModelForm):
    comment=forms.CharField(label='',widget=forms.TextInput(attrs={'placeholder':'Add comment here..',}) )
    class Meta:
        model=Comment
        fields=['comment',]


class commnet_updateForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['comment',]