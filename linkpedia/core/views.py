from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required

from core.forms import LoginForm, LinkForm
from core.models import LinkModel


def login(request):
    if request.user.id is not None:
        return redirect("home")

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            auth_login(request, form.user)
            return redirect("home")

        return render(request, 'login.html', {'form': form})

    return render(request, 'login.html', {'form': LoginForm()})


def logout(request):
    if request.method == "POST":
        auth_logout(request)
        return render(request, 'logout.html')

    return redirect("home")


@login_required
def home(request):
    links = LinkModel.objects.all().order_by('titulo')
    context = {
        'links': links
    }
    return render(request, 'index.html', context)


@login_required
def link_create(request):
    if request.method == "POST":
        form = LinkForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = LinkForm()

    context = {
        'form': form,
        'titulo_pagina': 'Cadastrar link'
    }
    return render(request, 'link_form.html', context)


@login_required
def link_update(request, pk):
    link = get_object_or_404(LinkModel, pk=pk)

    if request.method == "POST":
        form = LinkForm(request.POST, instance=link)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = LinkForm(instance=link)

    context = {
        'form': form,
        'titulo_pagina': 'Atualizar link'
    }
    return render(request, 'link_form.html', context)


@login_required
def link_delete(request, pk):
    link = get_object_or_404(LinkModel, pk=pk)

    if request.method == "POST":
        link.delete()
        return redirect("home")

    context = {
        'link': link
    }
    return render(request, 'link_confirm_delete.html', context)