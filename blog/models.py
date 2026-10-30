from django.db import models
from django.contrib.auth.models import User
# Create your models here.

#post models
class postmodel(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField()
    Author=models.ForeignKey(User, on_delete=models.CASCADE)
    created_on=models.DateTimeField(auto_now_add=True)

    # ordering by most recent created post will be show first
    class Meta:
        ordering=('-created_on',)

    #comment count. relationship between post and comment model
    def comment_count(self):
        return self.comment_set.all().count()

    def comments(self):
        return self.comment_set.all()
    def __str__(self):
        return self.title

# comment model
class Comment(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    post=models.ForeignKey(postmodel, on_delete=models.CASCADE)
    comment=models.CharField(max_length=200,)

    def __str__(self):
        return self.comment