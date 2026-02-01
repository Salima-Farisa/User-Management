from .views import login_page, signup_page, home, forgotpassword_page, update_page, logout_page
from django.urls import path

urlpatterns = [
    path('', login_page, name="login"),
    path('login/', login_page, name="login"),
    path('signup/', signup_page, name="signup"),
    path('home/', home, name="home"),
    path('forgotpassword/', forgotpassword_page, name="forgotpassword"),
    path('update/', update_page, name="update"),
    path('logout/', logout_page, name="logout"),
]
