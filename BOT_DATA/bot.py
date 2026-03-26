import requests
import json
from bs4 import BeautifulSoup
import time
import random
from fake_useragent import UserAgent # pip install fake-useragent

use = UserAgent()

def save_token(username, token):
    try:
        with open('Tokens.json', 'r') as f:
            tokens = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        tokens = []

    # check: username already আছে কিনা
    found = False
    for item in tokens:
        if item["username"] == username:
            item["token"] = token  # update token
            found = True
            break

    # না থাকলে নতুন add
    if not found:
        tokens.append({
            "username": username,
            "token": token
        })

    try:
        with open('Tokens.json', 'w') as f:
            json.dump(tokens, f, indent=4)
    except Exception as e:
        print("Error saving token:", e)


def load_token(username):
    try:
        with open('Tokens.json', 'r') as f:
            tokens = json.load(f)
            for item in tokens:
                if item.get("username") == username:  # safer
                    return item.get("token")
    except (FileNotFoundError, json.JSONDecodeError):
        print("No tokens found.")
    except Exception as e:
        print("Error loading token:", e)
    return None

def check_username_(username):
    url = "https://jaya9bangladesh.com/api/member/checkUsername"

    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Origin": "https://jaya9bangladesh.com",
        "Referer": "https://jaya9bangladesh.com/register/",
        "User-Agent": use.random,
    }

    payload = {
        "membercode": username
    }

    try:
        # 🔥 json= use করো (data=json.dumps না)
        res = requests.post(url, headers=headers, json=payload, timeout=10)

        print("Status:", res.status_code)

        try:
            return res.json()
        except:
            print("Raw:", res.text)

    except requests.exceptions.RequestException as e:
        print("Error:", e)
# Request headers
def get_access_token(username, password):
    time.sleep(5)  # 5 seconds delay before making the request
    url = "https://jaya9bangladesh.com/api/token"
    headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    'Host': "jaya9bangladesh.com",
    "Origin": "https://jaya9bangladesh.com",
    "Referer": "https://jaya9bangladesh.com/",
    "User-Agent": use.random
    }

    # JSON data
    data = {
    "membercode": "sahalom5",
    "password": "sahalom11",
    "domain": "https://jaya9bangladesh.com",
    "platform": "desktop",   # or "mobile"
    "option": "2"
}

    # POST request
    response = requests.post(url, headers=headers, json=data)

    # Response দেখানো
    try:
        return response.json()
    except:
        print(response.text)
 

def get_user_details(access_token):
    url = "https://jaya9bangladesh.com/api/member/details"


    headers = {
        'Accept':'application/json, text/plain, */*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'en-US,en;q=0.9',
        'Authorization': f'Bearer {access_token}',
        'Connection': 'keep-alive',
        'Host': 'jaya9bangladesh.com',
        'Referer': 'https://jaya9bangladesh.com/',
        'User-Agent': use.random,
    }
    try:
        res = requests.get(url, headers=headers, timeout=10)
        print("Status:", res.status_code)
        try:
            return res.json()
        except:
            print("Raw:", res.text)
    except requests.exceptions.RequestException as e:
        print("Error:", e)
    
def print_user_data(userdata):
    if not userdata:
        print("⚠️ No data received")
        return

    data = userdata.get("data", {})

    print("\n📊 STATUS INFO")
    print("Status:", userdata.get("code", "N/A"))
    print("Success:", userdata.get("success", "N/A"))

    print("\n👤 USER INFO")
    print("ID:", data.get("id"))
    print("Username:", data.get("membercode"))
    print("Currency:", data.get("currency"))
    print("Register Date:", data.get("register_date_time"))

    print("\n📧 CONTACTS")
    contacts = data.get("contacts", [])
    if contacts:
        for contact in contacts:
            print(f"{contact.get('contact_type')}: {contact.get('value')}")
    else:
        print("No contacts found")

    print("\n💰 MAIN BALANCE")
    wallets = data.get("wallets", [])
    main_balance = "Not found"

    for wallet in wallets:
        if wallet.get("wallet_code") == "MAIN":
            main_balance = wallet.get("balance")
            break

    print("Balance:", main_balance)

    print("\n🎁 EXTRA")
    print("Reward Balance:", data.get("reward_balance"))
    print("Member Group:", data.get("member_group"))
    print("Login IP:", data.get("login_ip"))


def check_wallet(access_token):
    url = 'https://jaya9bangladesh.com/api/member/wallets'
    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': f'Bearer {access_token}',
        'Connection': 'keep-alive',
        'Host': 'jaya9bangladesh.com',
        'Referer':'https://jaya9bangladesh.com/',
        'User-Agent': use.random,
    }
    try:
        res = requests.get(url, headers=headers, timeout=10)
        print("Status:", res.status_code)
        try:
            return res.json()
        except:
            print("Raw:", res.text)
    except requests.exceptions.RequestException as e:
        print("Error:", e)
    except Exception as e :
        print("Unexpected Error:", e)

    '''
    test_username = "RKKINGS"
            test_password = "rockyvai"
    '''

def print_wallets(userdata):
    # Check if the response is valid
    if not userdata.get("success") or "data" not in userdata:
        print("No wallet data found.")
        return

    wallets = userdata["data"].get("wallets", [])
    if not wallets:
        print("No wallets available.")
        return

    print("=== Wallets Information ===")
    for wallet in wallets:
        code = wallet.get("wallet_code", "N/A")
        balance = wallet.get("balance", "0")
        primary = "Yes" if wallet.get("is_primary") else "No"
        seamless = "Yes" if wallet.get("is_seamless") else "No"
        localization = ", ".join([v.get("en", "") for v in wallet.get("localization", [])])
        
        print(f"Wallet Code : {code}")
        print(f"Balance     : {balance}")
        print(f"Primary     : {primary}")
        print(f"Seamless    : {seamless}")
        print(f"Localization: {localization}")
        print("-----------------------------")
    
