from django.shortcuts import render
# app_paye/views/type_entreprise.py
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib import messages
#from django.db.models import Q
from django.db.models import Q, Value, CharField
from django.db.models.functions import Concat

from Spaye.models import TypeEntreprise
from  Spaye.forms import TypeEntrepriseForm

from .models import EtatEmploye
from .forms import EtatEmployeForm


class TypeEntrepriseListView(ListView):
    model = TypeEntreprise
    template_name = "type_entreprise/list.html"
    context_object_name = "items"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset().annotate(
            libelle_full=Concat("libelle_lat", Value(" | "), "libelle_ar", output_field=CharField())
        )
        q = (self.request.GET.get("q") or "").strip()
        if q:
            qs = qs.filter(
                Q(code__icontains=q) | Q(libelle_lat__icontains=q) | Q(libelle_ar__icontains=q)
            )
        return qs.order_by("libelle_lat")


class TypeEntrepriseCreateView(CreateView):
    model = TypeEntreprise
    form_class = TypeEntrepriseForm
    template_name = "type_entreprise/form.html"
    success_url = reverse_lazy("typeentreprise_list")

    def form_valid(self, form):
        messages.success(self.request, "Type d’entreprise créé avec succès.")
        return super().form_valid(form)

class TypeEntrepriseUpdateView(UpdateView):
    model = TypeEntreprise
    form_class = TypeEntrepriseForm
    template_name = "type_entreprise/form.html"
    success_url = reverse_lazy("typeentreprise_list")

    def form_valid(self, form):
        messages.success(self.request, "Type d’entreprise modifié avec succès.")
        return super().form_valid(form)

class TypeEntrepriseDeleteView(DeleteView):
    model = TypeEntreprise
    template_name = "type_entreprise/confirm_delete.html"
    success_url = reverse_lazy("typeentreprise_list")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Type d’entreprise supprimé.")
        return super().delete(request, *args, **kwargs)

class TypeEntrepriseDetailView(DetailView):
    model = TypeEntreprise
    template_name = "type_entreprise/detail.html"
    context_object_name = "obj"

 

class EtatEmployeListView(ListView):
    model = EtatEmploye
    template_name = "etat_employe/list.html"
    context_object_name = "items"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = (self.request.GET.get("q") or "").strip()
        if q:
            qs = qs.filter(
                Q(code__icontains=q)
                | Q(libelle_lat__icontains=q)
                | Q(libelle_ar__icontains=q)
            )
        return qs.order_by("libelle_lat")

class EtatEmployeCreateView(CreateView):
    model = EtatEmploye
    form_class = EtatEmployeForm
    template_name = "etat_employe/form.html"
    success_url = reverse_lazy("etatemploye_list")

    def form_valid(self, form):
        messages.success(self.request, "État employé créé avec succès.")
        return super().form_valid(form)

class EtatEmployeUpdateView(UpdateView):
    model = EtatEmploye
    form_class = EtatEmployeForm
    template_name = "etat_employe/form.html"
    success_url = reverse_lazy("etatemploye_list")

    def form_valid(self, form):
        messages.success(self.request, "État employé modifié avec succès.")
        return super().form_valid(form)

class EtatEmployeDeleteView(DeleteView):
    model = EtatEmploye
    template_name = "etat_employe/confirm_delete.html"
    success_url = reverse_lazy("etatemploye_list")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "État employé supprimé.")
        return super().delete(request, *args, **kwargs)

class EtatEmployeDetailView(DetailView):
    model = EtatEmploye
    template_name = "etat_employe/detail.html"
    context_object_name = "obj"

