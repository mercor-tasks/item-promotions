This application is a promotion management service for inventory items. Following are the models this application works on.

- User
- Item
- ItemCategory
- PromotionRule

---

A promotionRule has two parts to it. This is defined in the promotion expression itself.

1. What/Who it applies to?
2. How much promotion/offer/discount is applied?

A promotion expression looks like this.

```json
{
  "conditions": {
    "users": [],
    "items": [],
    "categories": []
  },
  "offer": {
    "percentage": {
      "percValue": 20,
      "capAmount": 10
    },
    "absolute": {
      "amount": 5
    }
  }
}
```

All the attributes must be present in an expression, values can be null/empty. This must be validated during creation of promoRule itself. Here's a breakdown and explanation of these attributes.
_Conditions_ define what/who this promotion applies to.

- users: The list of userids who this promotion applies to. If empty list or a null value, then it applies to all users, i.e. a GLOBAL promotion.
- items: The list of itemIds which this promotion applies to. If empty list or a null value, then check for categories attribute.
- categories: The list of item categories ids this promo applies to.
- If `items` is null/empty, then promo is valid for all items falling under the categories mentioned.
- If `categories` is null/empty, then promo is valid for all items mentioned.

Following are some constraints for this promo expression. These constraints are to be validated and proper error message should be returned in case of validation failures while creating promotions.

- Both items and categories cannot be null/empty list for a promo expression at the same time.
- All the itemId, or itemCategoryId, and userId must exist in DB, and cannot be empty.
- In the offer section, either percentage value, or absolute value has to be present. Both cannot have non-null values at the same time (the example provided above is only for visualization purpose). So, two valid possibilities here.

  - percentage.percValue is non null, percentage.capAmount is non null, and absolute.amount is null. or,
  - percentage.percValue is null, percentage.capAmount is null, and absolute.amount is non null.

- If both categories and items are present while creating a promo expression, a validation needs to be done. If
  - any item doesn't fall under the mentioned categories. or,
  - any of the mentioned itemcategory doesn't have any item at all from the mentioned items.
    A bad request should be thrown while creating the promo expression with proper error message.
- There is no limit of how many promotion can be present for a specific item/category/user, and no validation is required for this. In the end, user will be choosing one of the existing ones while placing the order from UI (this UI is a different application and out of scope for our current implementation).

---

Duplicate promotions can be allowed to create. There is a separate cronjob service to deduplicate created promotions in database based and this can be ignored for current API validation. Duplicate promotion are the ones having same values in the promo expressions.
