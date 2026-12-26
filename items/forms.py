from django import forms
from django.core.exceptions import ValidationError
from .models import Item, Claim

class ItemsForm(forms.ModelsForm):
    class Meta:
        model = Item
        fields = [
            "item_type",
            "title",
            "category",
            "description",
            "loaction",
            "event_date",
            "image",
        ]
        widgets = {
            "description":forms.Textarea(attrs={"rows":5}),
            "event_date":forms.DateInput(attrs={"type":"date"})
        }
        def clean_image(self):
            image = self.cleaned_data.get("image")
            max_size = 5*1024*1024 #5
            if image and image.size > max_size:
                raise ValidationError("Choose an image smaller than 5 MB.")
            return image
class ClaimForm(forms.ModelForm):
    class Meta:
        model = Claim
        fields = ["message"]
        widgets = {
            "message":forms.Textarea(attrs={
                "rows":4,
                 "placeholder": "Explain why you think you can help identify or return this item.",
            }),
        }