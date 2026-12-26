from django.urls import path
from . import views

urlpatterns = [
    path("items/lost/",views.items_list,{"item_type":"LOST"}, name="lost-items"),
    path("items/found/",views.item_list,{"item_type":"FOUND"},name="found_items"),
    path("items/report/",views.item_create,name="item_create"),
    path("items/<int:pk>/edit/",views.items_update,name="items_update"),
    path("items/<int:pk>/delete/",views.items_delete,name="items_delete"),
    path("items/<int:pk>/claims/", views.item_claims, name="item_claims"),
    path("items/<int:pk>/claim/", views.claim_create, name="claim_create"),
    path("claims/<int:claim_id>/update/", views.claim_update, name="claim_update"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/my-claims/", views.my_claims, name="my_claims"),
]