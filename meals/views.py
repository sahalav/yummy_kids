

from django.shortcuts import render, get_object_or_404
from .models import Category,Meal

from django.shortcuts import render
from .models import Meal

def meal_list(request):
    query = request.GET.get('q')
    if query:
        meals = Meal.objects.filter(name__icontains=query)
    else:
        meals = Meal.objects.all()
    return render(request, 'meals/meal_list.html', {'meals': meals, 'query': query})


def meal_detail(request, pk):
    meal = get_object_or_404(Meal, pk=pk)
    return render(request, 'meals/meal_detail.html', {'meal': meal})
def home(request):
    categories = Category.objects.all()
    meals = Meal.objects.all()[:8]  # Latest meals
    carousel_meals = Meal.objects.all()[:3]  # Carousel

    return render(request, 'meals/home.html', {
        'categories': categories,
        'meals': meals,
        'carousel_meals': carousel_meals,
    })

def meal_list_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    meals = category.meals.all()  
    return render(request, 'meals/meal_list.html', {'category': category, 'meals': meals})


