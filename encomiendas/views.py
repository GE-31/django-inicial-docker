from django.shortcuts import render

# Create your views here.
from .forms import EncomiendaForm

def crear_encomienda(request):
    form = EncomiendaForm(request.POST or None)

    if form.is_valid():
        form.save()
        form = EncomiendaForm()  # limpiar formulario

    return render(request, 'formulario.html', {'form': form})