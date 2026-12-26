"""Shared constants for the Consumables integration."""

from __future__ import annotations

DOMAIN = "consumables"

CONF_BASE_URL = "base_url"
CONF_PAIRING_CODE = "pairing_code"
CONF_TOKEN = "token"
CONF_TENANT = "tenant"

# Server endpoints. The bridge token identifies the household on its own, so none of
# these take a tenant parameter.
PATH_PAIR = "/app/api/pair"
PATH_ADJUST = "/app/api/inventory/adjust"
PATH_QUERY = "/app/api/inventory/query"
PATH_ANSWER_LOCATION = "/app/api/inventory/answer-location"
PATH_ANSWER = "/app/api/inventory/answer"
PATH_UNDO = "/app/api/undo"
PATH_LOW = "/app/api/inventory/low"
PATH_INTERPRET = "/app/api/voice/interpret"
PATH_SHOPPING = "/app/api/shopping"
PATH_SHOPPING_ADD = "/app/api/shopping/add"
PATH_SHOPPING_CHECK = "/app/api/shopping/check"
PATH_SHOPPING_REMOVE = "/app/api/shopping/remove"
PATH_DISHES = "/app/api/dishes"
PATH_DISH_ADD = "/app/api/dishes/add"
PATH_DISH_EAT = "/app/api/dishes/eat"
PATH_DISH_MOVE = "/app/api/dishes/move"

# Intents handled locally by the bundled sentence templates. These are registered in
# Python rather than through intent_script/rest_command YAML, so installing the
# integration is the whole setup — there is nothing to paste into configuration.yaml.
INTENT_ADD = "AddConsumable"
INTENT_REMOVE = "RemoveConsumable"
INTENT_SET_STATE = "SetConsumableState"
# "There are actually five eggs" — overwrites the count rather than adding to it.
INTENT_SET_COUNT = "SetConsumableCount"
INTENT_QUERY = "QueryConsumable"
# "Where is the butter?" — reads the same row as QueryConsumable and phrases the
# other half of it, so it needs no endpoint of its own.
INTENT_WHERE = "WhereConsumable"
INTENT_LIST_LOW = "ListLowStock"
INTENT_SHOP_ADD = "AddToShoppingList"
INTENT_SHOP_LIST = "ListShopping"
INTENT_SHOP_CHECK = "CheckOffShopping"
INTENT_SHOP_REMOVE = "RemoveFromShoppingList"
# Home Assistant's own legacy shopping-list intent. Its built-in sentences claim
# "add X to the shopping list" and outrank ours, so we answer it too rather than
# leaving it to fail as "Unknown intent" on installs with no shopping_list set up.
INTENT_HASS_SHOP_ADD = "HassShoppingListAddItem"
# Answering "where does it live?" after adding something never stocked before.
INTENT_ANSWER_LOCATION = "AnswerLocation"
# Answering "did you mean X or Y?", and taking back the last thing this speaker did.
INTENT_ANSWER_CHOICE = "AnswerChoice"
INTENT_UNDO = "UndoLast"
# Leftovers and meal prep, both put away by the portion. One shape, two lists —
# the kind travels in a slot rather than in the intent name.
INTENT_DISH_ADD = "AddDish"
INTENT_DISH_EAT = "EatDish"
INTENT_DISH_LIST = "ListDish"
INTENT_DISH_MOVE = "MoveDish"

REQUEST_TIMEOUT = 15
