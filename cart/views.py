import flask
from Project.config_page import config_page
from cart.utils import sum_products
from shop.models import Product
import os, dotenv, requests


@config_page(template_name= 'cart.html')
def render_cart():
    # Вказуємо весь список продуктів, за тим беремо продукти з cookie і додаємо вертикальну риску між id продуквів у cookie
    list_products = [] #
    cookies = flask.request.cookies.get(key= 'list_products')
    if cookies:
        list_id_product = cookies.split('|')# list_id_product = ["", '1', '2', '3']
        for id in list_id_product:
            # Реагувати тільки якщо id знаходится у '', та рахуємо кількість усіх продуктів (по id)
            if id != '':
                count_id = list_id_product.count(id)
                # Отримуємо продукти з db по id 
                product: Product = Product.query.get(ident= id)
                # Якщо продукта або id нема у продуктах
                if [product, count_id] not in list_products:
                    # додаємо їх у список
                    list_products.append([product, count_id]) 
    # Повертаємо список
    return {'list_products': list_products}

def delete_product_to_cart():
    if flask.request.method == 'POST':
        # Створюємо можливість видаляти продукти з cart
        id_product = flask.request.form.get(key= "delete") # 1
        cookies = flask.request.cookies.get(key = "list_products").replace(f"|{id_product}|", '')
        # cookies = "1|1|1|2|2|2".replace("1|", "") = "2|2|2"
        response= flask.make_response(flask.redirect('/cart'))
        response.set_cookie(key= 'list_products', value= cookies)
        
        return response


ENV_PATH = os.path.abspath(os.path.join(__file__, "..", "..", ".env"))
dotenv.load_dotenv(dotenv_path= ENV_PATH )
MONOBANK_TOKEN = os.environ["MONOBANK_TOKEN"]
def payment():
    products_price = sum_products()
    payload = {
        "amount": int(products_price * 100),
        "ccy": 980,
        "redirectUrl": "/shop"
    }
    headers = {
        "X-Token": MONOBANK_TOKEN
    }
    response = requests.post("https://api.monobank.ua/api/merchant/invoice/create", json= payload, headers= headers)
    response_dict = response.json()
    payment_url = response_dict["pageUrl"]
    return flask.redirect(payment_url)
    

    