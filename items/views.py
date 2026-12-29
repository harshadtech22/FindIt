from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect,render
from django.views.decorators.http import require_POST

from .forms import ClaimForm, ItemsForm
from .models import Claim,Item


# Create your views here.
def home(request):
    latest_items = Item.objects.filter(is_resolved=False).select_related("owner")[:6]
    context = {
        "latestt_items":latest_items,
        
    }