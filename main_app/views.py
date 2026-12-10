from django.shortcuts import render, redirect
from .models import Car, Seller
from .forms import CarForm, SellerForm
from django.views.generic import CreateView, ListView , DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin



# Create your views here.
def homepage(request):
    return render(request, "homepage.html")

@login_required
def car_list(request):
    cars = Car.objects.all()
    return render(request, "car_list.html", {"cars": cars})

@login_required
def car_details(request, id):
    car = Car.objects.get(id=id)
    return render(request, "car_details.html", {"car": car})

@login_required
def car_create(request):
    if request.method == "POST":
        form = CarForm(request.POST)  # make a new form and put the body inside
        if form.is_valid():  # checks if the form is validand pases the validation
            car = form.save()  # saves the new author in the DB
            return redirect("/cars")
    form = CarForm()
    return render(request, "car_form.html", {"form": form})

@login_required
def update_car(request, id):
    car = Car.objects.get(id=id)
    if request.method == "POST":
        form = CarForm(request.POST, instance=car)  
        if form.is_valid():  
            car = form.save()  
            return redirect("/cars")
    form = CarForm(instance=car)
    return render(request, 'car_form.html', {'form': form})

@login_required
def delete_car(request,id):
    car = Car.objects.get(id=id)
    car.delete()
    return redirect('/cars')

class SellerCreateView(LoginRequiredMixin,CreateView):
    model=Seller
    template_name="seller_form.html"
    form_class=SellerForm
    success_url='/sellers'

class SellerListView(LoginRequiredMixin,ListView):
    model=Seller
    template_name='seller_list.html'
    context_object_name='sellers'

class SellerDetailView(LoginRequiredMixin,DetailView):
    model=Seller
    template_name='seller_details.html'
    context_object_name = 'seller'
    pk_url_kwarg = 'id'

class SellerUpdateView(LoginRequiredMixin,UpdateView):
    model = Seller
    template_name = 'seller_form.html'
    form_class = SellerForm
    success_url = "/sellers/"
    pk_url_kwarg = 'id'

class SellerDeleteView(LoginRequiredMixin,DeleteView):
    model= Seller
    success_url='/sellers'
    pk_url_kwarg='id'

from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home
