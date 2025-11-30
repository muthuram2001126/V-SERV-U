from django.urls import path
from .views import AllUsersView, RegisterUserView, LoginView,LogoutView

urlpatterns = [
    path("register/", RegisterUserView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("allUsers/", AllUsersView.as_view(), name="all-users"),
    path("allUsers/<uuid:pk>/", AllUsersView.as_view(), name="all-users-update-delete"),
]
