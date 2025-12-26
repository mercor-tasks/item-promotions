import json

from django.db import models


class ItemCategory(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name

    def c(self):
        return self._meta.get_fields


class Item(models.Model):
    name = models.CharField(max_length=64)
    category = models.ForeignKey(ItemCategory,
                                 on_delete=models.CASCADE,
                                 related_name='items')

    def __str__(self):
        return self.name


class SiteUser(models.Model):
    name = models.CharField(max_length=64)
    email = models.EmailField(max_length=256, unique=True)

    def __str__(self):
        return self.name


class PromoRule(models.Model):
    nickname = models.CharField(max_length=64)
    expression = models.TextField()
    is_global = models.BooleanField(default=False)

    def __str__(self):
        return self.nickname

    def _to_json(self):
        return {
            'nickname': self.nickname,
            'isGlobal': self.is_global,
            'rule': json.loads(self.expression),
        }
