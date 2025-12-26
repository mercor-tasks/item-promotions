import json

from utils.exceptions import BadRequestError, CustomHttpError, NotFoundError

from .models import PromoRule


def _validate_and_load_expression_json(expr: str):
    try:
        return json.loads(expr)
    except (ValueError, json.JSONDecodeError):
        raise BadRequestError(
            f"Provided expression is not a valid json: {expr}")


def _validate_expression_keys(expr: dict):
    if not ("conditions" in expr
            and "offer" in expr):
        raise BadRequestError(
            "conditions and offer must be present in expression")

    conditions = expr.get('conditions')
    if not ("users" in conditions
            and "items" in conditions
            and "categories" in conditions):
        raise BadRequestError(
            "users, items and categories must be present in conditions")

    offer = expr.get("offer")
    if not ("percentage" in offer
            and "absolute" in offer):
        raise BadRequestError(
            "both percentage and absolute must be present in offer")

    perc_offer = offer.get('percentage')
    if not ("percValue" in perc_offer
            and "capAmount" in perc_offer):
        raise BadRequestError(
            "both percValue and capAmount must be present in percentage offer")

    abs_offer = offer.get("absolute")
    if not "amount" in abs_offer:
        raise BadRequestError(
            "amount must be present in absolute offer")


def create_promo_from_json(data: dict) -> PromoRule:
    nickname = data.get('name')
    expression = data.get('promoRuleExpression')

    expression_json = _validate_and_load_expression_json(expression)

    _validate_expression_keys(expression_json)

    users_list = expression_json.get('conditions').get('users')
    is_global = users_list is None or len(users_list) == 0

    return PromoRule.objects.create(
        nickname=nickname,
        expression=expression,
        is_global=is_global
    )
