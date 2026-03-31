from django.shortcuts import render, HttpResponse

def index(request):
    return render(request, "index.html", {
        'user': "Ana",
        'children': 5,
        'warnings': 2,
        'registries': 4,
        'meetings': [
            {
                'address': 'Escola ABC',
                'atendee': 'João Santos',
                'time': '10:00',
            },
            {
                'address': 'Escola XYZ',
                'atendee': 'Mariana Alves',
                'time': '11:30',
            },
            {
                'address': 'Visita no Parque',
                'atendee': 'Lucas Pereira',
                'time': '14:00',
            },
        ],
    })
