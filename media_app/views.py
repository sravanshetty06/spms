from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from .models import MediaFile
from .forms import MediaUploadForm


@login_required
@role_required('admin')
def upload_media(request):
    if request.method == 'POST':
        form = MediaUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('media_list')
    else:
        form = MediaUploadForm()
    return render(request, 'media/upload.html', {'form': form})


@login_required
def media_list(request):
    media = MediaFile.objects.all().order_by('-uploaded_at')
    return render(request, 'media/list.html', {'media': media})


@login_required
@role_required('admin')
def edit_media(request, pk):
    media = get_object_or_404(MediaFile, pk=pk)
    if request.method == 'POST':
        form = MediaUploadForm(request.POST, request.FILES, instance=media)
        if form.is_valid():
            form.save()
            return redirect('media_list')
    else:
        form = MediaUploadForm(instance=media)
    return render(request, 'media/edit.html', {'form': form})


@login_required
@role_required('admin')
def delete_media(request, pk):
    media = get_object_or_404(MediaFile, pk=pk)
    if request.method == 'POST':
        media.delete()
        return redirect('media_list')
    return render(request, 'media/delete.html', {'media': media})
