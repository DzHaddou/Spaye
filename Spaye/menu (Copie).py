# core/menu.py

MENU = [
    {"label": "Tableau de bord", "icon": "home", "url": "home"},
    {"group": "Paie", "items": [
        {"label": "Périodes", "url": "payroll.periods"},
        {"label": "Calcul", "url": "payroll.run"},
        {"label": "Bulletins", "url": "payroll.payslips"},
        {"label": "Rappels", "url": "payroll.adjustments"},
        {"label": "Journaux", "url": "payroll.journals"},
        {"label": "États fiscaux", "url": "reports.tax"},
    ]},
    {"group": "Référentiels", "items": [
        {"label": "Employés", "url": "masters.employees"},
        {"label": "Contrats", "url": "masters.contracts"},
        {"label": "Indemnités", "url": "masters.earnings"},
        {"label": "Retenues", "url": "masters.deductions"},
        {"label": "Barèmes", "url": "masters.scales"},
    ]},
    {"group": "Parametres", "items": [
        {"label": "Types entreprises", "url": "masters.employees"},
  ]},

     
    {"group": "Dossier", "items": [
        {"label": "Paramètres", "url": "settings.organization"},
        {"label": "Utilisateurs & rôles", "url": "settings.users"},
        {"label": "Audit", "url": "settings.audit"},
    ]},
    {"group": "Documents", "items": [
        {"label": "Modèles", "url": "docs.templates"},
        {"label": "Archive", "url": "docs.archive"},
    ]},
    {"group": "Outils", "items": [
        {"label": "Imports", "url": "tools.imports"},
        {"label": "Exports", "url": "tools.exports"},
    ]},
    {"group": "Aide", "items": [
        {"label": "Centre d’aide", "url": "help.center"},
    ]},
]
