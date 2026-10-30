from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import postmodel,Comment
from .forms import postmodelform,postupdateform,postCommentform,commnet_updateForm

# Create your views here.
@login_required
def index(request):
    if request.method=='POST':
        form=postmodelform(request.POST)
        if form.is_valid():
            instance=form.save(commit=False)
            instance.Author=request.user
            instance.save()
            return redirect('home')
    else:
        form=postmodelform()
    post=postmodel.objects.all()
    return render(request,'blog/index.html',{'posts':post,'form':form})

# post detail & post comment
@login_required
def post_detail(request,pk):
    post=postmodel.objects.get(id=pk)
    if request.method=="POST":
        C_form=postCommentform(request.POST)
        if C_form.is_valid():
            instance=C_form.save(commit=False)
            instance.user=request.user
            instance.post=post
            instance.save()


            return redirect(reverse('blog_postdetail',kwargs={'pk':post.id}) +'?comments=open')

    else:
        C_form=postCommentform()
    context={
        'post':post,
        'form':C_form,

    }
    return render(request,'blog/postdetail.html',context)

# post update
@login_required
def postupdate(request,pk):
    post=postmodel.objects.get(id=pk)
    if post.Author != request.user:
        return redirect('home')
    
    if request.method=="POST":
        form=postupdateform(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('blog_postdetail',pk=post.id)
    else:
        form=postupdateform(instance=post)
    context={
        'post':post,
        'form':form,

    }
    return render(request,'blog/postedit.html',context)

#post delete
@login_required
def postdelete(request,pk):

    post=postmodel.objects.get(id=pk)
    if post.Author != request.user:
        return redirect('home')
    if request.method=='POST':
         post.delete()
         return redirect('home')
    return render(request,'blog/postdelete.html',{'post':post})

# Comment Update
def Edit_comment(request,pk):
    comment_id=get_object_or_404(Comment,id=pk ,user=request.user)
    post=comment_id.post
    if request.method =="POST":
        c_form=commnet_updateForm(request.POST, instance=comment_id)
        if c_form.is_valid():
           c_form.save()
           return redirect(reverse('blog_postdetail',kwargs={'pk':post.id,}) +'?comments=open')
    else:
        c_form=commnet_updateForm(instance=comment_id)
    context={
        'post':post,
        'comment_id':comment_id,
        'c_form':c_form,
     }
    return render(request,'blog/postdetail.html',context)

# comment delet
def comment_delete(request,pk):
    comment_id=get_object_or_404(Comment, id=pk ,user=request.user)
    post=comment_id.post
    comment_id.delete()

    return redirect(reverse('blog_postdetail',kwargs={'pk':post.id}) +'?comments=open')