# core/context_processors.py
from .menu import MENU

def menu(request):
    return {"MENU": MENU}
