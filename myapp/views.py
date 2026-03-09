from django.shortcuts import render, redirect
from .models import User
from .forms import UserForm

# Create your views here.

def user_list(request):
    records = User.objects.all()
    mydict = {'records': records}
    return render(request, 'listingpage.html', context=mydict)

def add_user(request):
    mydict = {}
    form = UserForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('/')

    mydict['form'] = form
    return render(request, 'Add.html', mydict)

def edit_user(request, id=None):
    one_rec = User.objects.get(pk=id)
    form = UserForm(request.POST or None, request.FILES or None, instance=one_rec)
    if form.is_valid():
        form.save()
        return redirect('/')
    mydict = {'form': form}
    return render(request, 'edit.html', context=mydict)
def delete_user(request, eid=None):
    one_rec = User.objects.get(pk=eid)
    if request.method == "POST":
        one_rec.delete()
        return redirect('/')
    return render(request, 'delete.html')

def view_user(request, eid=None):
    mydict = {}
    one_rec = User.objects.get(pk=eid)
    mydict['user'] = one_rec
    return render(request, 'view.html', mydict)