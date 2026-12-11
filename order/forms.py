from django import forms
from .models import Dish, Order

DISHES ={
    1: {"name": "Masala Dosa", "price": 80, "veg": True, "tag": ["crispy", "bestseller"], "about": "A south indian dish made with rice and lentil batter, filled with spiced mashed potatoes and served with coconut chutney and sambar."},
    2: {"name": "Filter Coffee", "price": 30, "veg": True, "tag": ["hot", "refreshing"], "about": "A strong and aromatic coffee made with filter paper."},
    3: {"name": "Idli Vada", "price": 60, "veg": True, "tag": ["healthy", "vegetarian"], "about": "A traditional south indian breakfast item made with fermented rice and lentil batter."},
    4: {"name": "Pongal", "price": 70, "veg": True, "tag": ["comfort food", "spicy"], "about": "A savory rice dish cooked with lentils and spices."},
    5: {"name": "biriyani", "price": 200, "veg": False, "tag": ["rich", "flavorful"], "about": "Aromatic rice dish cooked with meat or vegetables and a blend of spices."}
}

Dish_choice=[(dish_id, f"{info['name']} - Rs{info['price']}") for dish_id, info in DISHES.items()]

# class OrderForm(forms.Form):   using -> form
#     customer_name = forms.CharField(max_length=50, label="Your Name", widget=forms.TextInput(attrs={"placeholder" : "Yor Name"}))

#     # dish_id=forms.TypedChoiceField(choices=Dish_choice, coerce=int,label="Select Dish")
#     dish  = forms.ModelChoiceField(queryset=Dish.objects.all(), label="select Dish")

#     qty = forms.IntegerField(min_value=1, label="Quantity", widget=forms.NumberInput(attrs={"placeholder" : "Enter Quantity"}))

#     parcel = forms.BooleanField(required=False, label="Parcel Order", initial=False)



#     taking data from model
class OrderForm(forms.ModelForm):
    customer_name = forms.CharField(max_length=50, label="Your Name", widget=forms.TextInput(attrs={"placeholder" : "Yor Name"}))

    # dish_id=forms.TypedChoiceField(choices=Dish_choice, coerce=int,label="Select Dish")
    dish  = forms.ModelChoiceField(queryset=Dish.objects.all(), label="select Dish")

    # qty = forms.IntegerField(min_value=1, label="Quantity", widget=forms.NumberInput(attrs={"placeholder" : "Enter Quantity"}))

    parcel = forms.BooleanField(required=False, label="Parcel Order", initial=False)


    class Meta:
        model = Order
        fields = ["customer_name", "dish", "quantity", "parcel"]
        labels = {"customer_name": "Your Name", "dish": "Select Dish", "quantity": "Quantity", "parcel": "Parcel Order" }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['dish'].queryset =Dish.objects.filter(is_available=True)
        self.fields["dish"].queryset = Dish.objects.filter(is_available=True)
        # The model lets dish and quantity be empty (a cart order has neither),
        # but an order placed on this form still needs both.
        self.fields["dish"].required = True
        self.fields["quantity"].required = True


SERVICES={
    1: {"name": "Counter Service"},
    2: {"name": "Table Service"},
    3: {"name": "Takeaway & Delivery"}
}

Service_Choice=[(Service_id, f"{info['name']}") for Service_id, info in SERVICES.items() ]

class Services(forms.Form):
    user_name = forms.CharField(max_length=50, label="Your Name", widget=forms.TextInput(attrs={"placeholder" : "Yor Name"}))
    email = forms.EmailField(max_length=50, label="Your Email", widget=forms.TextInput(attrs={"placeholder" : "abc@gmail.com"}))
    ph_no = forms.IntegerField(label="Phone Number", widget=forms.NumberInput(attrs={"placeholder" : "Enter Phone Number"}))
    
    Service_id=forms.TypedChoiceField(choices=Service_Choice, coerce=int,label="Select Service")


    
    
    