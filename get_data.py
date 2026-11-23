#This is my ebay API live listing sourcer. It is used for extract ebay listings as json for local LLM testing and training.
#Possibly add this to ebay sourcer 1.2 after research. 
import os
from dotenv import load_dotenv
import base64
import requests
import json


load_dotenv("keys.env") #When loading from dotnevs make sure the the correct file is being loaded
key_1 = os.getenv("APP_ID")
key_2 = os.getenv("CERT_ID")

combinedstring = f"{key_1}:{key_2}"
utf8_string = combinedstring.encode("utf-8")
base64_bytes = base64.b64encode(utf8_string)
base64_string = base64_bytes.decode("utf-8")

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Authorization': f'Basic {base64_string}'
}

data = {
    'grant_type': 'client_credentials',
    'scope': 'https://api.ebay.com/oauth/api_scope'

}


acess_token = requests.post('https://api.ebay.com/identity/v1/oauth2/token',
                            headers=headers,
                            data=data) #Requests to get acess toiken
token_string = acess_token.json().get("access_token")

search_headers = {
    'Authorization': f'Bearer {token_string}',
    'X-EBAY-C-MARKETPLACE-ID': 'EBAY_US'
}

search_paramaters = {
    'q': 'Nvidia GeForce 5060ti 16gb',
    'limit': '10'#,  This limit is currently 10 listings for speed and requests.
   # 'sort': 'newlyListed',
    #'filter': 'buyingoptions: {FIXED_PRICE}',
    #'priceCurrency': 'USD'
    }
search_response = requests.get('https://api.ebay.com/buy/browse/v1/item_summary/search',
                               headers=search_headers,
                               params=search_paramaters) #provides the paramaters and link for the repsonse
raw_data = search_response.json() #Formats it into json
items = raw_data.get("itemSummaries", []) #formats it into list (maybe,rusty python)

#Creates a set of paramteters that will be accepted by my model pipeline, ignoring others
listings = [
    {
    "item_id": item.get("legacyItemId"),
    "title": item.get("title"),
    "condition": item.get("condition"),
    "price": float(rprice),
    "shipping_cost": float((item["shippingOptions"][0].get("shippingCost") or {}).get("value", 0.0)) if item.get("shippingOptions") else None, #AI generated line
    #"buying_options": item.get("buyingOptions", []), No buying options for now, increases complication
    "seller_feedback_score": (item.get("seller") or {}).get("feedbackScore"),
    "seller_feedback_pct": float(pct) if (pct := (item.get("seller") or {}).get("feedbackPercentage")) else None,
    "url": item.get("itemWebUrl", "").split("?")[0] or None,
    }
    for item in items
    if (rprice := (item.get("price") or {}).get("value"))
    ]
    



print(json.dumps(listings, indent=2))
#Dumps the JSON
#Eventually this info will be saved to a json lines file for testing but for nwo this is done