from django.db import models


class ArcType(models.Model):
    typeName = models.CharField('Назва типу', max_length=60)

    def __str__(self):
        return self.typeName


class ArcObj(models.Model):
    objName = models.CharField('Назва', max_length=100)
    objType = models.ForeignKey(ArcType, on_delete=models.CASCADE, verbose_name='Тип')
    descr = models.TextField('Опис')
    curAddress = models.CharField('Адреса', max_length=100, blank=True)
    image = models.ImageField('Фото', blank=True)

    def __str__(self):
        return self.objName
