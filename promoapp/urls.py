from django.urls import path

from . import views

urlpatterns = [
    path('item-categories', views.ItemCategoryView.as_view()),
    path('items', views.ItemView.as_view()),
    path('users', views.UserView.as_view()),
    path('promo-rule', views.PromoRuleView.as_view()),
]
