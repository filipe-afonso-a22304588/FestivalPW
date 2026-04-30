from django import forms

from .models import Concerto, Palco


class ConcertoForm(forms.ModelForm):
    class Meta:
        model = Concerto
        fields = ["hora", "banda", "dia","palco"]


class PalcoForm(forms.ModelForm):
    class Meta:
        model = Palco
        fields = ["nome", "capacidade", "imagem", "acessibilidade"]
