from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = Profile
        fields = [
            "profile_photo",
            "display_name",
            "email",
            "bio",
            "recovery_community",
            "show_community",
        ]

        widgets = {
            "display_name": forms.TextInput(attrs={
                "placeholder": "Your display name"
            }),
            "bio": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Tell us a little about yourself..."
            }),
            "recovery_community": forms.TextInput(attrs={
                "placeholder": "Your recovery community"
            }),
            "profile_photo": forms.FileInput(attrs={
                "accept": "image/jpeg,image/png"
            }),
            "show_community": forms.CheckboxInput(attrs={
                "aria-label": "Show recovery community"
            }),
        }

    def clean_profile_photo(self):
        photo = self.cleaned_data.get("profile_photo")

        if photo and "profile_photo" in self.changed_data:
            if photo.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    "Your photo must be smaller than 5 MB."
                )

            if photo.image.format not in ("JPEG", "PNG"):
                raise forms.ValidationError(
                    "Please upload a JPG or PNG image."
                )

        return photo