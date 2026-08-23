from django import forms


class PhotoUploadForm(forms.Form):

    image = forms.ImageField(
        required=True
    )

    date = forms.DateField(
        required=True,
        input_formats=["%Y-%m-%d"],
    )