from django import forms
from accounts.models import details

class DetailsForm(forms.ModelForm):
    class Meta:
        model = details
        fields = ['name', 'roll_number', 'sex', 'first_semister_results', 'second_semister_results', 'backloks']
