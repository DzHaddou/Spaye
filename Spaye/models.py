from django.db import models
import uuid
# Create your models here.

# ------------------------------------------------------------
# Base abstraite
# ------------------------------------------------------------
class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


# ------------------------------------------------------------
#ٌ Referentiel global)
# ------------------------------------------------------------

class TypeEntreprise(BaseModel):
    code = models.CharField(max_length=20, unique=True)
    libelle_lat = models.CharField(max_length=255)
    libelle_ar = models.CharField(max_length=255)

    def __str__(self):
        return self.libelle_lat



class EtatEmploye(BaseModel):
    code = models.CharField(max_length=20)
    libelle_lat = models.CharField(max_length=255)
    libelle_ar = models.CharField(max_length=255)
    touche_allocation_familiale = models.BooleanField(default=False)
    def __str__(self):
        return self.libelle_lat


class CategorieSocioProfessionnelle(BaseModel):
    code = models.CharField(max_length=20)
    libelle_lat = models.CharField(max_length=255)
    libelle_ar = models.CharField(max_length=255)
    def __str__(self):
        return self.libelle_lat

