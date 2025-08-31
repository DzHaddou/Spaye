from django import forms
from Spaye.models import TypeEntreprise

class TypeEntrepriseForm(forms.ModelForm):
    class Meta:
        model = TypeEntreprise
        fields = ["code", "libelle_lat",  "libelle_ar"]  
        widgets = {
                     "code": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex: SARL"}),
                     "libelle_lat": forms.TextInput(attrs={"class": "form-control", "placeholder": "Société à responsabilité limitée"}),
                     "libelle_ar": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            
                 }

    from django import forms
from .models import EtatEmploye

class EtatEmployeForm(forms.ModelForm):
    class Meta:
        model = EtatEmploye
        fields = ["code", "libelle_lat", "libelle_ar", "touche_allocation_familiale"]
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex: ACTIF"}),
            "libelle_lat": forms.TextInput(attrs={"class": "form-control", "placeholder": "Libellé (latin)"}),
            "libelle_ar": forms.TextInput(attrs={"class": "form-control", "placeholder": "التسمية"}),
            "touche_allocation_familiale": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
                     