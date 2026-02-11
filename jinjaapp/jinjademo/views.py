from django.shortcuts import render


def dashboard_page(request):
    return render(request, "dashboard.html")

def jinja_dashboard(request):
    return render(request, "dashboard.jinja", {
        'name': 'Om Prakash',
        'topic': 'Jinja Templates',
        'items': ['Python', 'Django', 'Jinja2']
    })