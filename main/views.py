from django.shortcuts import render
from .models import Brand, Car

# Create your views here.

def home(request):
    brands=Brand.objects.all()
    cars=Car.objects.all()
    context={
        'brands':brands,
        'cars':cars,
        'title':'Mashinalar olami'

    }
    return render(request,'main/index.html', context)


def car_detail(request, car_id):
    car=Car.objects.get(id=car_id)
    brands=Brand.objects.all()
    context={
        'car':car,
        'brands':brands
    }
    return render(request, 'main/detail.html', context)

def car_by_brand(request, brand_id):
    brands=Brand.objects.all()
    cars=Car.objects.filter(brand_id=brand_id)
    brand=Brand.objects.get(id=brand_id)
    context={
        'brands':brands,
        'cars':cars,
        'title':brand.name
    }
    return render(request, 'main/index.html', context)

def add_car(request):
    print(request.GET)
    return render(request, 'main/add_car.html')