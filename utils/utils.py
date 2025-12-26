import uuid

from django.db.models import Model


def _gen_uuid() -> str:
    return uuid.uuid4().hex


def _model_to_json(model: Model):
    data = {}
    for _field in model._meta.get_fields():
        data[_field] = getattr(model, _field)
    return data
