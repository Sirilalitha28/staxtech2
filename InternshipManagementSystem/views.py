from django.contrib import messages
from django.shortcuts import render
def contact_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # In real case, you can save to database or send email
        messages.success(request, "Message sent successfully! We’ll contact you soon.")
        return render(request, 'contact.html')

    return render(request, 'contact.html')
