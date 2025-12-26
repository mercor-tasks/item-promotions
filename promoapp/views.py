import json

from django.forms.models import model_to_dict
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from utils.decorators import handle_exception

from .create_promo import create_promo_from_json
from .db_query import (create_item_category_from_json, create_item_from_json,
                       create_user_from_json, get_item_by_id,
                       get_item_category_by_id, get_promo_rule_by_id,
                       get_user_by_id)


@method_decorator([csrf_exempt, handle_exception], name='dispatch')
class PromoRuleView(View):

    def get(self, request):
        promo_id = request.GET.get('promoId')
        promo_rule = get_promo_rule_by_id(promo_id)
        return JsonResponse(promo_rule._to_json())

    def post(self, request):
        body = json.loads(request.body)
        promo_rule = create_promo_from_json(body)
        return JsonResponse(promo_rule._to_json())


@method_decorator([csrf_exempt, handle_exception], name='dispatch')
class ItemView(View):

    def get(self, request):
        item_id = request.GET.get('itemId')
        item = get_item_by_id(item_id)
        return JsonResponse(model_to_dict(item))

    def post(self, request):
        body = json.loads(request.body)

        item = create_item_from_json(body)

        return JsonResponse(model_to_dict(item))


@method_decorator([csrf_exempt, handle_exception], name='dispatch')
class ItemCategoryView(View):

    def get(self, request):
        category_id = request.GET.get('categoryId')
        category = get_item_category_by_id(category_id)
        return JsonResponse(model_to_dict(category))

    def post(self, request):
        body = json.loads(request.body)

        item_category = create_item_category_from_json(body)

        return JsonResponse(model_to_dict(item_category))


@method_decorator([csrf_exempt, handle_exception], name='dispatch')
class UserView(View):

    def get(self, request):
        user_id = request.GET.get('userId')
        user = get_user_by_id(user_id)
        return JsonResponse(model_to_dict(user))

    def post(self, request):
        body = json.loads(request.body)

        user = create_user_from_json(body)

        return JsonResponse(model_to_dict(user))
