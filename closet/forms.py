from django import forms

from .models import ClothingItem, Outfit


class ClothingItemForm(forms.ModelForm):

    class Meta:
        model = ClothingItem

        fields = [
            'name',
            'category',
            'color',
            'brand',
            'size',
            'season',
            'occasion',
            'price',
            'image',
            'purchase_date',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter clothing name'
            }),

            'color': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter color'
            }),

            'brand': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter brand'
            }),

            'size': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter size'
            }),

            'occasion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Casual, Party, College...'
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price'
            }),

            'purchase_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }


class OutfitForm(forms.ModelForm):

    class Meta:
        model = Outfit

        fields = [
            'name',
            'items',
            'occasion',
            'mannequin_image',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Casual Day Out'
            }),

            'items': forms.CheckboxSelectMultiple(),

            'occasion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'College, Party, Casual...'
            }),

            'mannequin_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }

    def __init__(self, *args, **kwargs):

        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)

        if user:

            self.fields['items'].queryset = (
                ClothingItem.objects.filter(
                    user=user
                )
            )

        else:

            self.fields['items'].queryset = (
                ClothingItem.objects.none()
            )