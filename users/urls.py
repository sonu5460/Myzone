from django.urls import path
from .views import sign_up,login_page,logoutView,profile
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('sign_up/',sign_up, name="sign_up"),
    path('login/',login_page , name="loginView"),
    path('logout/',logoutView,name='logout'),
    path('userprofile/<str:username>/',profile , name='profile'),
    path('password_reset/',auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'),name='password_reset'),
    path('pass_reset_done/',auth_views.PasswordResetDoneView.as_view(template_name='users/pass_reset_done.html'),name='password_reset_done'),
    path('pass_reset_confirm/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='users/pass_reset_confirm.html'),name='password_reset_confirm'),
    path('pass_reset_complete/',auth_views.PasswordResetCompleteView.as_view(template_name='users/pass_reset_complete.html'),name='password_reset_complete'),
]
