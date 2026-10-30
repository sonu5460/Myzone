from django.urls import path

from blog.views import index,post_detail,postupdate,postdelete,Edit_comment,comment_delete

urlpatterns=[
    path('home/',index,name='home'),
    path('postdetail/<int:pk>/',post_detail,name='blog_postdetail'),
    path('postupdate/<int:pk>/',postupdate, name='postupdate'),
    path('postdelete/<int:pk>/',postdelete,name='postdelete'),
    path('edit_comment/<int:pk>/',Edit_comment,name='edit_comment'),
    path('comment_delete/<int:pk>',comment_delete,name='comment_delete')
]