from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Item

User = get_user_model()


class FindItPageTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username = "owner",password="test-password-123"
        )
        self.other_user = User.objects.create_user(
            username= "vistor",password="test-password-456"
        )
        self.item = Item.objects.create(
            owner = self.owner,
            item_type=Item.ItemType.LOST,
            title ="Blue water bottle",
            category=Item.category.OTHER,
            description="A blue bottle with a sticker",
            location="Library entrance",
            event_date=date(2026,12,1)
        )
    def test_homepage_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code,200)
    def test_lost_listing_shows_open_report(self):
        response = self.client.get(reverse("lost_items"))
        self.assertEqual(response.status_code,200)
        self.assertContains(response,"Blue Water Bottle")
    def test_non_owner_cannot_open_edit_pages(self):
        self.client.login(username="vistor",password="test-password-456")
        response = self.client.get(
            reverse("item_update",args=[self.item.pk])
        )
        self.assertEqual(response.status_code,404)