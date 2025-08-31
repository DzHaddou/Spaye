"""
URL configuration for Pr_SPaye project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from Spaye.views  import (
    TypeEntrepriseListView, TypeEntrepriseCreateView, TypeEntrepriseUpdateView,
    TypeEntrepriseDeleteView, TypeEntrepriseDetailView
)
from Spaye.views import (
    EtatEmployeListView, EtatEmployeCreateView, EtatEmployeUpdateView,
    EtatEmployeDeleteView, EtatEmployeDetailView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('TypesEntrepr/', TemplateView.as_view(template_name='types_entreprises.html'), name='TypesEntrepr'),

    path("type-entreprise/", TypeEntrepriseListView.as_view(), name="typeentreprise_list"),
    path("type-entreprise/nouveau/", TypeEntrepriseCreateView.as_view(), name="typeentreprise_create"),
    path("type-entreprise/<uuid:pk>/modifier/", TypeEntrepriseUpdateView.as_view(), name="typeentreprise_update"),
    path("type-entreprise/<uuid:pk>/supprimer/", TypeEntrepriseDeleteView.as_view(), name="typeentreprise_delete"),
    path("type-entreprise/<uuid:pk>/", TypeEntrepriseDetailView.as_view(), name="typeentreprise_detail"),
    path("etat-employe/", EtatEmployeListView.as_view(), name="etatemploye_list"),
    path("etat-employe/nouveau/", EtatEmployeCreateView.as_view(), name="etatemploye_create"),
    path("etat-employe/<uuid:pk>/modifier/", EtatEmployeUpdateView.as_view(), name="etatemploye_update"),
    path("etat-employe/<uuid:pk>/supprimer/", EtatEmployeDeleteView.as_view(), name="etatemploye_delete"),
    path("etat-employe/<uuid:pk>/", EtatEmployeDetailView.as_view(), name="etatemploye_detail"),

]
