from django.urls import path
from . import views

urlpatterns = [
    path("items/lost/", views.item_list,
         {"item_type": "LOST"}, name="lost_items"),

    path("items/found/", views.item_list,
         {"item_type": "FOUND"}, name="found_items"),

    path("items/report/", views.item_create,
         name="item_create"),

    path("items/<int:pk>/", views.item_detail,
         name="item_detail"),

    path("items/<int:pk>/edit/", views.item_update,
         name="item_update"),

    path("items/<int:pk>/delete/", views.item_delete,
         name="item_delete"),

    path("items/<int:pk>/claims/", views.item_claims,
         name="item_claims"),

    path("items/<int:pk>/claim/", views.claim_create,
         name="claim_create"),

    path("claims/<int:claim_id>/update/", views.claim_update,
         name="claim_update"),

    path("dashboard/", views.dashboard,
         name="dashboard"),

    path("dashboard/my-claims/", views.my_claims,
         name="my_claims"),
]