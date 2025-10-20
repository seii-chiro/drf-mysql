from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users import views
from rest_framework.authtoken import views as auth_views

app_name = "users"
router = DefaultRouter()
router.register("users", views.UserView)

urlpatterns = [
    path("", include(router.urls)),
    path("get_token/", auth_views.obtain_auth_token, name="get_token"),
]
