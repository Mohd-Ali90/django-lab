from .models import Car, Seller
from django import forms


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ["brand_name", "model_year"]

class SellerForm(forms.ModelForm):
    class Meta:
        model= Seller
        fields = ['seller_name','selling_price','is_available','car']