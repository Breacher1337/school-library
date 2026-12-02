from django.conf import settings
from django.shortcuts import render
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.contrib import messages


# Create your views here.


def index(request):
    return render(request, "aclc_library/index.html")


def error_404_view(request, exception):
    return render(request, '404.html')

def error_500_view(request):
    return render(request, '500.html')

def inquiry(request):
    if request.method == 'POST':
        name = request.POST.get('first_name') + ' ' + request.POST.get('last_name') 
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        message = request.POST.get('message')

        send_mail(
            subject='Inquiry from ' + name, 
            message= f"""
            Name: {name}
            Email: {email}
            Phone Number: {phone_number}
            Message: {message}
            """,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=settings.INQUIRY_RECIPIENTS,
            fail_silently=False
        )
        messages.success(request, 'Your inquiry has been sent!')
        return redirect('index')
 
    return render(request, "aclc_library/inquiry.html")