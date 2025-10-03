import flask
from shop.models import Product


def sum_products():
    cookies = flask.request.cookies.get(key= 'list_products')
    cookies = cookies.replace("||", "|")[1:-1]
    list_product_id = cookies.split('|')
    sum_product = 0
    for id in list_product_id:
        product = Product.query.get(ident= id)
        sum_product += product.price
    return sum_product


