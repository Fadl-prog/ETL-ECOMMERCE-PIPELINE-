from sqlalchemy import create_engine , String , ForeignKey , DateTime
from sqlalchemy.orm import declarative_base , Mapped, mapped_column 
from datetime import datetime 

#creation of the engine 

db_url : str = "mysql+pymysql://root:password@localhost/ecommerce"
engine = create_engine(db_url)

#creation of the base for the tables

Base = declarative_base()

#creation of the tables for the database

#customers table

class Customer(Base):
    __tablename__ = "customers"

    id : Mapped[int] = mapped_column(primary_key = True)
    name : Mapped[str] = mapped_column(String(100))
    email : Mapped[str] = mapped_column(String(100))
    city : Mapped[str] = mapped_column(String(100))
    first_name : Mapped[str] = mapped_column(String(100))
    family_name : Mapped[str] = mapped_column(String(100))

#products table

class Product(Base):
    __tablename__ = "products"

    id : Mapped[int] = mapped_column(primary_key = True)
    name : Mapped[str] = mapped_column(String(100))
    category : Mapped[str] = mapped_column(String(100))
    price : Mapped[int] = mapped_column()
    stock : Mapped[int] = mapped_column()
    total_price : Mapped[int] = mapped_column()
    category_price : Mapped[str] = mapped_column(String(100))


#orders table (table de liaison)

class Order(Base):
    __tablename__ = "orders"

    id : Mapped[int] = mapped_column(primary_key = True)
    customer_id : Mapped[int] = mapped_column(ForeignKey("customers.id"))
    product_id : Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity : Mapped[int] = mapped_column()
    order_date : Mapped[datetime] = mapped_column(DateTime)
    order_month : Mapped[int] = mapped_column()
    order_year : Mapped[int] = mapped_column()

class TotalPricePerCategory(Base):
    __tablename__ = "total_price_per_category"

    id : Mapped[int] = mapped_column(primary_key = True)
    category : Mapped[str] = mapped_column(String(100))
    total_price : Mapped[int] = mapped_column()

class ProductsPerCustomer(Base):
    __tablename__ = "products_per_customer"

    id : Mapped[int] = mapped_column(primary_key = True)
    customer_id : Mapped[int] = mapped_column()
    product_id : Mapped[int] = mapped_column()

class CustomerPerProduct(Base):
    __tablename__ = "customer_per_product"

    id : Mapped[int] = mapped_column(primary_key = True)
    product_id : Mapped[int] = mapped_column()
    customer_id : Mapped[int] = mapped_column()


Base.metadata.create_all(engine)