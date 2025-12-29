import requests
import json
from tabulate import tabulate

# DEFINING APIs INTERFACE
def define_api_interface():
    """demonstarte defining an api interface"""
    print("\n-------DEFINING APIs INTERFACE-------")
    api_url = "https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=5bf2a5f18c0877b10038045f2cdaac77"
    supported_methods = ["GET"]
    print(f"API ENDPOINT : {api_url}")
    print(f"SUPPORTED METHODS : {supported_methods}")

# Remote API Examples with error handling
def remote_api_example():
    print("\n-------REMOTE API EXAMPLES-------")
    # Example 1: OpenWeatherMap API (Get Current Weather Data)
    url_age = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agnify API Responsege(Predict Age):")
        print(tabulate(data.items(), heders=['Field', 'Value']))
    except requests. exceptions.RequestException as e:
        print("Error fetching data from Agnify API:", e)
    #Example 2 : coingecko API (Get Cryptocurrency Prices)
    url_crypto = "https://import requests
import json
from tabulate import tabulate

# DEFINING APIs INTERFACE
def define_api_interface():
    """demonstarte defining an api interface"""
    print("\n-------DEFINING APIs INTERFACE-------")
    api_url = "https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=5bf2a5f18c0877b10038045f2cdaac77"
    supported_methods = ["GET"]
    print(f"API ENDPOINT : {api_url}")
    print(f"SUPPORTED METHODS : {supported_methods}")

# Remote API Examples with error handling
def remote_api_example():
    print("\n-------REMOTE API EXAMPLES-------")
    # Example 1: OpenWeatherMap API (Get Current Weather Data)
    url_age = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agnify API Responsege(Predict Age):")
        print(tabulate(data.items(), heders=['Field', 'Value']))
    except requests. exceptions.RequestException as e:
        print("Error fetching data from Agnify API:", e)
    #Example 2 : coingecko API (Get Cryptocurrency Prices)
    url_crypto = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-hJ7L8TqbnRMNsHQjqczWAnUL"
    try:
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoingecko API response (Bitcoin Price USD):")
        print(tabulate(crypto_data.items(),headers=["currency","price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching data from Coingecko API:", e)
    # Example 3: COVID-19 API (Global statistics)
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        print(f"\nCOVID_19 Global Cases: {covid_data['cases']:,},Deaths: {covid_data['deaths']:}")
    except requests.exceptions.RequestException as e:
        print("Error fetching data from COVID-19 API:", e)
    def api_from_command_line():
        print("\n-------API FROM COMMAND LINE-------")
       try:
        post_id = input("Enter Post ID (1-100):")
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url)
        response.raise_for_status()
        post = response.json()
        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching post data:", e)
    except ValueError:
        print("Invalid input. Please enter a numeric Post ID.")s"
    try:
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoingecko API response (Bitcoin Price USD):")
        print(tabulate(crypto_data.items(),headers=["currency","price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching data from Coingecko API:", e)
    # Example 3: COVID-19 API (Global statistics)
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        print(f"\nCOVID_19 Global Cases: {covid_data['cases']:,},Deaths: {covid_data['deaths']:}")
    except requests.exceptions.RequestException as e:
        print("Error fetching data from COVID-19 API:", e)
    def api_from_command_line():
        print("\n-------API FROM COMMAND LINE-------")
       try:
        post_id = input("Enter Post ID (1-100):")
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url)
        response.raise_for_status()
        post = response.json()
        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching post data:", e)
    except ValueError:
        print("Invalid input. Please enter a numeric Post ID.")
    3