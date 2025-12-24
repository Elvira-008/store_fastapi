from fastapi import FastAPI
from shop_app.api import users, category, subcategory, product, productimage, review, auth
import uvicorn
from shop_app.admin.setup import setup_admin
from shop_app.api.auth import auth_router

shop_app = FastAPI(title='Store_project')
shop_app.include_router(users.users_router)
shop_app.include_router(category.category_router)
shop_app.include_router(subcategory.subcategory_router)
shop_app.include_router(product.product_router)
shop_app.include_router(productimage.product_image_router)
shop_app.include_router(review.review_router)
shop_app.include_router(auth.auth_router)
setup_admin(shop_app)




if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8002)
