from django import forms
from .models import Equipement

class EquipementForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = '__all__'
        widgets = {
            'date_acquisition': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'code_inventaire': forms.TextInput(attrs={'class': 'form-control'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
            'marque': forms.TextInput(attrs={'class': 'form-control'}),
            'etat': forms.Select(attrs={'class': 'form-select'}),
            'salle': forms.TextInput(attrs={'class': 'form-control'}),
        }