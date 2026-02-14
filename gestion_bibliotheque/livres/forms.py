from django import forms
from .models import Emprunt, Livre

class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['livre']
        widgets = {
            'livre': forms.Select(attrs={'class': 'form-control'}),
        }

class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'auteur': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
        }