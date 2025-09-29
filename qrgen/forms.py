from django import forms

class QRCODEForm(forms.Form):
    data = forms.CharField(
        label='Data', required=False,
        max_length=200,
        widget=forms.TextInput(attrs={'placeholder': 'Enter some text or leave blank'})
    )
    url = forms.URLField(
        label='URL', required=False,
        max_length=200
    )
    file = forms.FileField(
        label='Upload File (PDF/Image)', required=False
    )
