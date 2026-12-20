from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SMSForm
from .models import SMSHistory
from .services import send_sms


def index(request):
    if request.method == 'POST':
        form = SMSForm(request.POST)

        if form.is_valid():
            recipient = form.cleaned_data['recipient']
            message = form.cleaned_data['message']

            success, feedback = send_sms(recipient, message)

            SMSHistory.objects.create(
                recipient=recipient,
                message=message,
                status='Submitted' if success else 'Failed'
            )

            if success:
                messages.success(request, feedback)
            else:
                messages.error(request, feedback)

            return redirect('index')

    else:
        form = SMSForm()

    history = SMSHistory.objects.all()[:20]

    return render(request, 'sms_app/index.html', {
        'form': form,
        'history': history
    })