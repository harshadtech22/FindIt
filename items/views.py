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
        "latest_items": latest_items,
        "lost_count": Item.objects.filter(
            item_type=Item.ItemType.LOST, is_resolved=False
        ).count(),
        "found_count": Item.objects.filter(
            item_type=Item.ItemType.FOUND, is_resolved=False
        ).count(),
    }
    return render(request,"home.html",context)
def item_list(request,item_type):
    items=Item.objects.filter(
        item_type=item_type, is_resloved=False
    ).select_related("owner")
    query = request.GET.get("q").strip()
    category = request.GET.get("category","").strip()

    if query:
        items=items.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(location__icontains=query)
        )
    if category:
        items = items.filter(category=category)

    context ={
        "items":items,
        "query":query,
        "selected_category":category,
        "category_choices":Item.Category.choices,
        "page_title":"Lost items" if item_type == Item.ItemType.LOST else "Found items",
    }
    return render(request, "items/item_list.html",context)
def item_detail(request, pk):
    item = get_object_or_404(Item.objects.select_related("owner"), pk=pk)
    already_claimed = False
    if request.user.is_authenticated:
        already_claimed = item.claims.filter(claimant=request.user).exixts()
    return render(request, "items/item_detail.html",{
                  "item":item,
                  "claim_form":ClaimForm(),
                  "already_claimed":already_claimed,
    })
@login_required
def item_create(request):
    form = ItemsForm(request.POST or None,request.FILES or None)
    if request.method == "POST" and form.is_vaild():
        item = form.save(commit=False)
        item.owner = request.user
        item.save()
        messages.success(request, "Your report has been published")
        return redirect("item_detail",pk=item.pk)
    return render(request, "items/item_form.html", {
        "form":form,
        "page_title":"Report an item",
    })

@login_required
def item_updated(request, pk):
    item = get_object_or_404(Item, pk=pk, owner=request.user)
    form = ItemsForm(request.POST or None, request.FILES or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your report has been updated")
        return redirect("item_detail", pk=item.pk)
    return render(request, "items/item_form.html", {
        "form": form,
        "page_title": "Edit report",
    })


@login_required
def item_delete(request,pk):
    item = get_object_or_404(Item,pk=pk, owner=request.user)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Your report has been deleted.")
        return redirect("dashboard")
    return render(request, "items/item_confirm_delete.html", {"item":item})

@login_required
@require_POST
def claim_create(requet, pk):
    item = get_object_or_404(Item, pk=pk)
    if item.owner_id == request.user.id:
        messages.error(request, "You cannot submit a claim on your own report.")
        return redirect("item_detail", pk=item.pk)
    if item.is_resolved:
        messages.error(request,"This report has already been resolved.")
        return redirect("item_detail",pk=item.pk)
    if Claim.objects.filter(item=item, claimant=request.user).exists():
        messages.info(request, "You have already submitted a claim for this report.")
        return redirect("item_detail", pk=item.pk)

    form = ClaimForm(request.POST)
    if form.is_valid():
        claim = form.save(commit=False)
        claim.item = item
        claim.claimant = request.user
        claim.save()
        messages.success(request,"Your caim has been sent to the report owner.")
    else:
        messages.error(request,"Please enter a vaild claim message.")
    return redirect("item_detail",pk=item.pk)
@login_required
def dashboard(request):
    my_items = Item.objects.filter(owner=request.user)
    context = {
        "my_items": my_items[:8],
        "item_count": my_items.count(),
        "claim_count": Claim.objects.filter(claimant=request.user).count(),
        "imcoming_claim_count":Claim.objects.filter(item__owner = request.user).count(),

    }
    return render(request, "items/dashboard.html",context)

@login_required
def my_claims(request):
    claims = Claim.objects.filter(claimant=request.user).select_related("item")
    return render(request, "items/my_claims.html",{"claims":claims})

@login_required
def item_claims(request, pk):
    item = get_object_or_404(Item, pk=pk, owner=request.user)
    claims = item.claims.select_related("claimant")
    return render(request, "items/claim_list.html",{
        "item":item,
        "claims":claims,
    })

@login_required
@require_POST
def claim_update(request,claim_id):
    claim = get_object_or_404(
        Claim.objects.select_related("item"),
        pk=claim_id,
        item__owner=request.user,
    )
    new_status = request.POST.get("status")
    if new_status not in [Claim.Status.APPROVED,Claim.Status.REJECTED]:
       messages.error(request,"Invalid claim action.")
       return redirect("item_claims", pk=claim.item_id)

    with transaction.atomic():
        item = Item.objects.select_for_update().get(pk=claim.item_id)
        if new_status == Claim.Status.APPROVED and item.is_resolved:
            messages.error(request,"This item has already been resolved.")
            return redirect("item_claims",pk=item.pk)
        claim.status = new_status
        claim.save(update_fields=["status"])
        if new_status == Claim.Status.APPROVED:
            item.is_resolved = True
            item.save(update_fields=["is_resolved"])
            Claim.objects.filter(
                item=item, status=Claim.Status.PENDING
            ).exclude(pk=claim.pk).update(status=Claim.Status.REJECTED)
    messages.success(request, "The claim has been updated.")
    return redirect("item_claims", pk=claim.item_id)

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request,user)
        messages.success(request,"Your account has been created.")
        return redirect("dashboard")
    return render(request, "registration/register.html",{"form":form})
