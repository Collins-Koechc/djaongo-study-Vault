from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Q
from .models import Note, Tag
from .forms import NoteForm
# Create your views here.

@login_required
def note_list(request):
    notes = Note.objects.filter(user=request.user).order_by('-updated_at')

    query = request.GET.get('q')
    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__name__icontains=query)
        )
    tag_name = request.GET.get('tag')
    if tag_name:
        notes = notes.filter(tags__name=tag_name)
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            form.save_m2m()
            return redirect('note_list')
    else:
        form = NoteForm()       

    context = {
        'notes': notes,
        'form': form,
        'tags': Tag.objects.all(),
        'query': query,
        'selected_tag': tag_name,
    }  
    return render(request, 'notes/note_list.html', context)

@login_required
def update_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/update_note.html', {'form': form, 'note': note})                





@login_required
def delete_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.delete()
    return redirect('note_list')      

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('note_list')
    else:
        form = UserCreationForm()
    return render(request, 'notes/signup.html', {'form': form})            
