from sqlalchemy import Column , Integer , String , Float , ForeignKey , DateTime , func
from sqlalchemy.orm import relationship #if we don't use relationship here , we would have to manually joins the table everytime:

from database import Base

class Customer(Base):
    __tablename__='customers'

    id=Column(Integer , primary_key=True , index=True)
    name=Column(String(100), nullable=False)
    email=Column(String(100),unique=True)
    phone=Column(String(15), unique=True)
    address=Column(String(200))

    #Relationship: one customer can have many orders

    orders= relationship("Order", back_populates="customer")  
    # BACK_POPULATES creates a bidirectional relationship you can navigate in BOTH directions

class Order(Base):
    __tablename__="orders"


    id = Column(Integer, primary_key=True, index=True)
    customer_id=Column(Integer , ForeignKey("customers.id"), nullable=False)
    product_name=Column(String(100), nullable=False)
    quantity=Column(Integer, nullable=False)
    price_per_unit=Column(Float, nullable=False)
    total_price=Column(Float)
    order_date=Column(DateTime(timezone=True), server_default=func.now())

    #Relationships
    customer=relationship("Customer", back_populates="orders")
    invoice=relationship("Invoice", back_populates="order", uselist=False)

#INVOICE TABLE 

class Invoice(Base):
    __tablename__="invoices"

    id=Column(Integer , primary_key=True , index=True)
    order_id=Column(Integer , ForeignKey("orders.id"), nullable=False)
    invoice_number=Column(String(50), unique=True , nullable=False)
    amount=Column(Float , nullable=False)
    generated_date=Column(DateTime(timezone=True), server_default=func.now())

    #Relationships
    order=relationship("Order", back_populates="invoice")


from datetime import datetime, timedelta
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

class PendingUpdate(Base):
    __tablename__ = "pending_updates"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    new_email = Column(String, nullable=True)
    new_phone = Column(String, nullable=True)
    otp = Column(String, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    customer = relationship("Customer", backref="pending_updates")
