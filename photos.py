import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lvivarc.settings')
django.setup()

from django.core.files.base import ContentFile

from lvivarc.models import ArcObj, ArcType

ITEMS = [
    ('Микола', 'Церква святого Миколая', 'Церкви та монастирі',
     'Церква святого Миколая (Львів)', 'вул. Богдана Хмельницького, 28А', 'nicholas'),
    ('арсенал', 'Королівський арсенал', 'Оборонні споруди',
     'Королівський арсенал (Львів)', 'вул. Підвальна, 13', 'arsenal'),
    ('Чорна', 'Чорна кам’яниця', 'Цивільна архітектура',
     "Чорна кам'яниця", 'пл. Ринок, 4', 'black_house'),
]


def download(url):
    request = Request(url, headers={'User-Agent': 'lvivarc-student-project/1.0'})
    with urlopen(request, timeout=20) as response:
        return response.read()


for word, name, type_name, article, address, filename in ITEMS:
    obj = ArcObj.objects.filter(objName__contains=word).first()
    if obj is None:
        arctype, _ = ArcType.objects.get_or_create(typeName=type_name)
        obj = ArcObj.objects.create(objName=name, objType=arctype,
                                    descr='Додайте опис.', curAddress=address)
    if obj.image and obj.image.storage.exists(obj.image.name):
        print(name, '- фото вже є')
        continue
    try:
        query = urlencode({'action': 'query', 'format': 'json', 'prop': 'pageimages',
                           'piprop': 'thumbnail', 'pithumbsize': 960,
                           'redirects': 1, 'titles': article})
        data = json.loads(download('https://uk.wikipedia.org/w/api.php?' + query))
        url = next(iter(data['query']['pages'].values()))['thumbnail']['source']
        extension = os.path.splitext(url.split('?')[0])[1].lower()
        obj.image.save(filename + extension, ContentFile(download(url)))
        print(name, '- фото додано')
    except Exception as error:
        print(name, '- фото не завантажено:', error)
