from . import orders, ingredients, customer, payment, promotion, review, order_details, sandwich


def load_routes(app):
    app.include_router(orders.router)
    app.include_router(order_details.router)
    app.include_router(sandwich.router)
    app.include_router(payment.router)
    app.include_router(promotion.router)
    app.include_router(review.router)
    app.include_router(customer.router)
    app.include_router(ingredients.router)

