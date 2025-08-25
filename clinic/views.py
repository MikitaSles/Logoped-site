from django.shortcuts import render, get_object_or_404, redirect
from .models import Service, Specialist, Testimonial
from .forms import BookingForm, ContactForm
from .models import Specialist

def index(request):
    services = Service.objects.filter(is_active=True)[:6]
    testimonials = Testimonial.objects.filter(is_public=True).order_by('-created_at')[:5]
    form = BookingForm(request.POST or None)
    specialists = Specialist.objects.all()[:12]
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('thanks')
    return render(request, 'index.html', {'services':services,'testimonials':testimonials,"specialists": specialists, 'form':form})

def services(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', {'services':services})

def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk, is_active=True)
    return render(request, 'service_detail.html', {'service':service})

def specialist_detail(request, pk):
    specialist = get_object_or_404(Specialist, pk=pk)
    return render(request, 'specialist_detail.html', {'specialist':specialist})

# clinic/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Service, Specialist, Testimonial
from .forms import BookingForm, ContactForm

def booking(request):
    initial = {}
    sid = request.GET.get('service')
    if sid:
        try:
            initial['service'] = Service.objects.get(pk=int(sid))
        except (Service.DoesNotExist, ValueError):
            pass

    form = BookingForm(request.POST or None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('thanks')
    return render(request, 'booking.html', {'form': form})

def thanks(request):
    return render(request, 'thanks.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import BookingForm, ContactForm

def contacts(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        # Здесь можно подключить отправку письма или запись в БД.
        messages.success(request, "Сообщение отправлено! Мы свяжемся с вами.")
        return redirect('contacts')
    return render(request, 'contacts.html', {'form': form})

from .models import ContactMessage

def contacts(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        ContactMessage.objects.create(
            name=form.cleaned_data["name"],
            phone=form.cleaned_data["phone"],
            message=form.cleaned_data.get("message", "")
        )
        messages.success(request, "Спасибо! Мы свяжемся с вами в ближайшее время.")
        return redirect('contacts')
    return render(request, 'contacts.html', {'form': form})