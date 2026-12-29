
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin  # type: ignore
from django.urls import path, include # type: ignore
from items import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.home, name='home'),
    path("accounts/register/", views.register, name="register"),
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login"
    ),
    path("account/logout/", auth_views.LogoutView.as_view(),name="logout"),
    path("",include("items.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
