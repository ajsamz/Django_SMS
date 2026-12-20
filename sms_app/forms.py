from django import forms
import re


class SMSForm(forms.Form):
    recipient = forms.CharField(
        max_length=20,
        label='Recipient Phone Number',
        widget=forms.TextInput(attrs={
            'placeholder': '09XXXXXXXXX or +639XXXXXXXXX',
            'class': 'form-control',
            'type': 'tel'
        })
    )

    message = forms.CharField(
        max_length=160,
        label='Message',
        widget=forms.Textarea(attrs={
            'placeholder': 'Type your message here...',
            'class': 'form-control',
            'rows': 5,
            'id': 'message-input',
            'maxlength': 160
        })
    )

    def clean_recipient(self):
        recipient = self.cleaned_data['recipient'].strip()
        recipient = re.sub(r'[\s-]', '', recipient)

        if re.fullmatch(r'09\d{9}', recipient):
            recipient = '+63' + recipient[1:]

        elif re.fullmatch(r'639\d{9}', recipient):
            recipient = '+' + recipient

        if not re.fullmatch(r'\+639\d{9}', recipient):
            raise forms.ValidationError(
                'Please enter a valid Philippine mobile number.'
            )

        return recipient

    def clean_message(self):
        message = self.cleaned_data['message'].strip()

        if not message:
            raise forms.ValidationError(
                'Message cannot be empty.'
            )

        return message