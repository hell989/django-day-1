from django.shortcuts import render

from django.http import HttpResponse
def home(request):
    people = [
        {'name': 'Alice', 'age': 30},
         {'name': 'David', 'age': 20},
        {'name': 'Bob', 'age': 15},
        {'name': 'Charlie', 'age': 35},
         {'name': 'Sandip', 'age': 17},
          {'name': 'Saksham', 'age': 16},
    ]
   
    for person in people:
        print(person['name'], person['age'])

    return render(request, 'index.html', context={'people': people})
def about(request):
    context = {"page_title": "About Us"}
    return render(request, 'about.html', context=context)  

def contact(request):
    context = {"page_title": "Contact Us"}
    return render(request, 'contact.html', context=context) 