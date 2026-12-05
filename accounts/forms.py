from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(
        label="Username",
        max_length=255,
        widget=forms.TextInput(attrs={"placeholder": "Enter your username"})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"placeholder": "Enter your password"})
    )