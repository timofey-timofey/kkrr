from django.shortcuts import render, redirect
from .models import Zakaz, Client, Status, StatusHistory

def add_zakaz(request):
    if request.method == 'POST':
        client, created = Client.objects.get_or_create(
            name=request.POST['client_name'],
        )

        status = Status.objects.get(name='в обработке')

        zakaz = Zakaz.objects.create(
            client=client,
            tovar=request.POST['tovar'],
            status=status
        )

        StatusHistory.objects.create(zakaz=zakaz, status=status)

        return redirect('all_zakazs')

    return render(request, 'add_zakaz.html')


def all_zakazs(request):
    zakazs = Zakaz.objects.all()
    return render(request, 'all_zakazs.html', {'zakazs': zakazs})

def update_status(request, zakaz_id):
    zakaz = Zakaz.objects.get(id=zakaz_id)

    if request.method == 'POST':
        new_status = Status.objects.get(name=request.POST['status'])

        zakaz.status = new_status
        zakaz.save()

        StatusHistory.objects.create(zakaz=zakaz, status=new_status)

        return redirect('all_zakazs')

    statuses = Status.objects.all()
    return render(request, 'update_status.html', {'zakaz': zakaz, 'statuses': statuses})


def search(request):
    query = request.GET.get('q', '')
    zakazs = []

    if query:
        zakazs = Zakaz.objects.filter(client__name__icontains=query)

    return render(request, 'search.html', {'zakazs': zakazs, 'query': query})