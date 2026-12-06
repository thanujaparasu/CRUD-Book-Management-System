
from django.shortcuts import render, redirect, get_object_or_404
from .models import LibraryResource


def resource_list(request):
    resources = LibraryResource.objects.all()
    return render(request, 'resources/resource_list.html', {
        'resources': resources
    })


def add_resource(request):
    if request.method == 'POST':
        LibraryResource.objects.create(
            resource_name=request.POST.get('resource_name'),
            author_name=request.POST.get('author_name'),
            category=request.POST.get('category'),
            rental_fee=request.POST.get('rental_fee'),
            is_available=request.POST.get('is_available') == 'True'
        )
        return redirect('resource_list')

    return render(request, 'resources/add_resource.html')


def update_resource(request, resource_id):
    resource = get_object_or_404(LibraryResource, resource_id=resource_id)

    if request.method == 'POST':
        resource.resource_name = request.POST.get('resource_name')
        resource.author_name = request.POST.get('author_name')
        resource.category = request.POST.get('category')
        resource.rental_fee = request.POST.get('rental_fee')
        resource.is_available = request.POST.get('is_available') == 'True'
        resource.save()
        return redirect('resource_list')

    return render(request, 'resources/update_resource.html', {
        'resource': resource
    })


def delete_resource(request, resource_id):
    resource = get_object_or_404(LibraryResource, resource_id=resource_id)

    if request.method == 'POST':
        resource.delete()

    return redirect('resource_list')

