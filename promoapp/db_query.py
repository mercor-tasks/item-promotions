from utils.exceptions import BadRequestError, ConflictError, NotFoundError

from .models import Item, ItemCategory, PromoRule, SiteUser


def _get_obj_by_id(model, _id: str | int, check_exists: bool = True):
    obj_filtered = model.objects.filter(id=_id)

    if check_exists is True and not obj_filtered.exists():
        raise NotFoundError(
            f"DB Object not found for model {model} and id {_id}")

    return obj_filtered.first()


def get_item_category_by_id(_id: str | int) -> ItemCategory:
    return _get_obj_by_id(ItemCategory, _id, True)


def create_item_category_from_json(data: dict) -> ItemCategory:
    name = data.get('name')

    return ItemCategory.objects.create(
        name=name,
    )


def get_item_by_id(_id: str | int) -> Item:
    return _get_obj_by_id(Item, _id, True)


def create_item_from_json(data: dict) -> Item:
    name = data.get('name')
    category_id = data.get('categoryId')

    try:
        category = get_item_category_by_id(category_id)
    except NotFoundError:
        raise BadRequestError(f"ItemCategory not found for id: {category_id}")

    return Item.objects.create(
        name=name,
        category=category,
    )


def get_user_by_id(_id: str | int) -> SiteUser:
    return _get_obj_by_id(SiteUser, _id, True)


def create_user_from_json(data: dict) -> Item:
    name = data.get('name')
    email = data.get('email')

    if SiteUser.objects.filter(email=email).exists():
        raise ConflictError(f"User already exists with emailId: {email}")

    return SiteUser.objects.create(
        name=name,
        email=email,
    )


def get_promo_rule_by_id(_id: str | int) -> PromoRule:
    return _get_obj_by_id(PromoRule, _id, True)
