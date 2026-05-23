from django import forms
from .models import Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['address_line', 'city', 'pincode', 'state', 'phone']
        widgets = {
            'address_line': forms.Textarea(attrs={'rows': 2, 'class': 'w-full border rounded p-2'}),
            'city': forms.TextInput(attrs={'class': 'w-full border rounded p-2'}),
            'pincode': forms.TextInput(attrs={'class': 'w-full border rounded p-2'}),
            'state': forms.TextInput(attrs={'class': 'w-full border rounded p-2'}),
            'phone': forms.TextInput(attrs={'class': 'w-full border rounded p-2'}),
        }
