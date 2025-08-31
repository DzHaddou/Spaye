from django.contrib import admin
from .models import TypeEntreprise
from .models import EtatEmploye
@admin.register(TypeEntreprise)
class TypeEntrepriseAdmin(admin.ModelAdmin):
    list_display = ("code", "libelle_lat", "created_at")
    search_fields = ("code", "libelle_lat" )
    list_filter = ("libelle_lat",)
    ordering = ("libelle_lat",)

@admin.register(EtatEmploye)
class EtatEmployeAdmin(admin.ModelAdmin):
    list_display = ("code", "libelle_lat", "libelle_ar", "touche_allocation_familiale", "created_at")
    search_fields = ("code", "libelle_lat", "libelle_ar")
    list_filter = ("touche_allocation_familiale",)
    ordering = ("libelle_lat",)
