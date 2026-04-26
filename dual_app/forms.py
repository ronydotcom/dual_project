from django import forms 
from dual_app.models import*

class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = '__all__'
