from django.shortcuts import render

from django.http import HttpResponse
def home(request):
    people = [
        {'name': 'Alice', 'age': 30},
        {'name': 'Bob', 'age': 15},
        {'name': 'Charlie', 'age': 35},
    ]
    vegetables = ['Carrot', 'Broccoli', 'Spinach']
    for person in people:
        print(person['name'], person['age'])

    return render(request, 'index.html', context={'people': people, 'vegetables': vegetables})

def about(request):
    return HttpResponse("<h1>About Us</h1><p>This is the about page.</p>")  
