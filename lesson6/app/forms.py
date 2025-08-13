from django import forms
import re
from .models import *

class OrdersForm(forms.Form):
    # title = forms.CharField(max_length=120,label='orders',
    #                         widget=forms.TextInput(attrs={'class':'form-control'}))
    # price = forms.DecimalField(max_digits=10,label='price'
    #                            required=True)
    quantity = forms.IntegerField()
    required_data = forms.CharField(label='text',required=False,widget=forms.Textarea(attrs={'class':'form-control',
                                                                                             'rows':5}))
    product = forms.ModelChoiceField(empty_label='Products',
                                        label='products',queryset=Product.objects.all(),
                                        widget=forms.Select(attrs={'class':'form-control'}))
    
    customer = forms.ModelChoiceField(empty_label='Customer',
                                        label='customer',queryset=Customer.objects.all(),
                                        widget=forms.Select(attrs={'class':'form-control'}))
    
    # class Meta:
    #     model = Orders
    #     fields = ['product','customer','quantity','required_data']