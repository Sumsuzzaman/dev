from django.shortcuts import redirect, render

from .forms import DailyNoteForm
from .models import DailyNote

# Create your views here.

def home(request):

    if request.method == 'POST':
        form = DailyNoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = DailyNoteForm()  

    notes = DailyNote.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'myForm': form, 'myNotes': notes})


