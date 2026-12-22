from django.db import migrations

DATA = {
    'Церкви та монастирі': [(
        'Церква святого Миколая',
        'Один із найдавніших храмів Львова, збудований імовірно між 1264 і 1340 роками.',
        'вул. Богдана Хмельницького, 28А')],
    'Оборонні споруди': [(
        'Королівський арсенал',
        'Зведений у 1639–1646 рр. Частину вартості будівництва сплатив король Владислав IV Ваза. '
        'Використовувався як склад зброї та входив до системи міських укріплень.',
        'вул. Підвальна, 13')],
    'Цивільна архітектура': [(
        'Чорна кам’яниця',
        'Житловий будинок на площі Ринок, відомий темним різьбленим фасадом у стилі ренесансу.',
        'пл. Ринок, 4')],
}


def add_data(apps, schema_editor):
    ArcType = apps.get_model('lvivarc', 'ArcType')
    ArcObj = apps.get_model('lvivarc', 'ArcObj')
    for type_name, objects in DATA.items():
        arctype = ArcType.objects.create(typeName=type_name)
        for name, descr, address in objects:
            ArcObj.objects.create(objType=arctype, objName=name, descr=descr, curAddress=address)


class Migration(migrations.Migration):
    dependencies = [('lvivarc', '0001_initial')]
    operations = [migrations.RunPython(add_data, migrations.RunPython.noop)]
