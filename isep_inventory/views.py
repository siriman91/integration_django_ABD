from django.shortcuts import render, get_object_or_404, redirect
from .models import Equipement
from .forms import EquipementForm

def dashboard(request):
    total = Equipement.objects.count()
    disponibles = Equipement.objects.filter(etat='Disponible').count()
    en_panne = Equipement.objects.filter(etat='En panne').count()
    en_maintenance = Equipement.objects.filter(etat='En maintenance').count()
    return render(request, 'dashboard.html', {
        'total': total, 'disponibles': disponibles,
        'en_panne': en_panne, 'en_maintenance': en_maintenance,
    })

def equipement_list(request):
    equipements = Equipement.objects.all()
    # Recherche
    q = request.GET.get('q')
    if q:
        equipements = equipements.filter(designation__icontains=q) | equipements.filter(code_inventaire__icontains=q)
    # Filtres
    categorie = request.GET.get('categorie')
    if categorie:
        equipements = equipements.filter(categorie=categorie)
    etat = request.GET.get('etat')
    if etat:
        equipements = equipements.filter(etat=etat)
    return render(request, 'equipement_list.html', {'equipements': equipements})

def equipement_create(request):
    if request.method == 'POST':
        form = EquipementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('equipement_list')
    else:
        form = EquipementForm()
    return render(request, 'equipement_form.html', {'form': form})

def equipement_detail(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    return render(request, 'equipement_detail.html', {'equipement': equipement})

def equipement_update(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    if request.method == 'POST':
        form = EquipementForm(request.POST, instance=equipement)
        if form.is_valid():
            form.save()
            return redirect('equipement_list')
    else:
        form = EquipementForm(instance=equipement)
    return render(request, 'equipement_form.html', {'form': form})

def equipement_delete(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    if request.method == 'POST':
        equipement.delete()
        return redirect('equipement_list')
    return render(request, 'equipement_confirm_delete.html', {'equipement': equipement})