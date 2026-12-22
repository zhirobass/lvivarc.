from django.shortcuts import get_object_or_404, render

from .models import ArcObj, ArcType


def index(request):
    return render(request, 'index.html', {'typelist': ArcType.objects.all()})


def listobj(request, type_id):
    arctype = get_object_or_404(ArcType, id=type_id)
    return render(request, 'listobj.html', {'type': arctype, 'list': arctype.arcobj_set.all()})


def arcobj(request, obj_id):
    obj = get_object_or_404(ArcObj, id=obj_id)
    return render(request, 'arcobj.html', {'type': obj.objType, 'obj': obj})
