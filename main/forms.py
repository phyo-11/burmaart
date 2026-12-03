from django import forms
from . models import Order

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name","email","phone_number","shipping_address"]
        labels = {
            "full_name": "Full Name",
            "email": "Email",
            "phone_number": "Phone Number",
            "shipping_address": "Shipping Address",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Your full name",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "you@example.com",
            }),
            "phone_number": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "+959........",
            }),
            "shipping_address": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Street, township, city",
            }),
        }