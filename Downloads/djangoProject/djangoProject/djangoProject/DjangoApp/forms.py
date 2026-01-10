from django import forms
from DjangoApp.models import *


class ChefForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ChefForm, self).__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

    class Meta:
        model = Chef
        fields = '__all__'
        exclude = ['user']


class CookingClassForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(CookingClassForm, self).__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

    class Meta:
        model = CookingClass
        fields = '__all__'
