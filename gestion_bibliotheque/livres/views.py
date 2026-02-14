from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count
from .models import Livre, Emprunt
from .forms import EmpruntForm, LivreForm


# ============ ACCUEIL ============
def accueil(request):
    """Page d'accueil avec statistiques"""
    # Nombre de livres disponibles
    livres_disponibles = Livre.objects.filter(disponible=True).count()

    # Auteur qui a publié le plus de livres
    auteur_top = Livre.objects.values('auteur').annotate(
        nb_livres=Count('id')
    ).order_by('-nb_livres').first()

    # Derniers emprunts
    derniers_emprunts = Emprunt.objects.select_related('livre').all()[:5]

    context = {
        'livres_disponibles': livres_disponibles,
        'auteur_top': auteur_top,
        'derniers_emprunts': derniers_emprunts,
    }
    return render(request, 'livres/accueil.html', context)


# ============ LIVRES ============
def liste_livres(request):
    """Liste des livres avec pagination (5 par page)"""
    livres_list = Livre.objects.all()

    # Pagination - 5 livres par page
    paginator = Paginator(livres_list, 5)
    page_number = request.GET.get('page')
    livres = paginator.get_page(page_number)

    return render(request, 'livres/liste_livres.html', {'livres': livres})


# ============ EMPRUNTS ============
def liste_emprunts(request):
    """Liste des emprunts avec pagination (5 par page)"""
    emprunts_list = Emprunt.objects.select_related('livre').all()

    # Pagination - 5 emprunts par page
    paginator = Paginator(emprunts_list, 5)
    page_number = request.GET.get('page')
    emprunts = paginator.get_page(page_number)

    return render(request, 'livres/liste_emprunts.html', {'emprunts': emprunts})


def ajouter_emprunt(request):
    """Formulaire pour ajouter un emprunt"""
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            # Marquer le livre comme indisponible
            livre = emprunt.livre
            if livre.disponible:
                livre.disponible = False
                livre.save()
                emprunt.save()
                messages.success(request, f'Livre "{livre.titre}" emprunté avec succès!')
                return redirect('liste_emprunts')
            else:
                messages.error(request, 'Ce livre n\'est pas disponible!')
    else:
        form = EmpruntForm()

    return render(request, 'livres/ajouter_emprunt.html', {'form': form})


def retour_emprunt(request, id):
    """Marquer un emprunt comme retourné"""
    emprunt = get_object_or_404(Emprunt, id=id)

    if request.method == 'POST':
        # Marquer le livre comme disponible
        livre = emprunt.livre
        livre.disponible = True
        livre.save()

        # Supprimer l'emprunt
        emprunt.delete()
        messages.success(request, f'Livre "{livre.titre}" retourné avec succès!')
        return redirect('liste_emprunts')

    return render(request, 'livres/confirmation_retour.html', {'emprunt': emprunt})