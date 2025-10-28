
# Used when frontend sends data to create a new customer.
from pydantic import BaseModel , EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    name:str
    email:EmailStr
    phone:Optional[str] =None
    address:Optional[str]=None

# Used when backend sends customer data back.

class Customer(BaseModel):
    id:int
    name:str
    email:str
    phone:Optional[str]
    address:Optional[str]

    model_config = {"from_attributes": True}




# OrderCreate → user sends new order:

class OrderCreate(BaseModel):
    customer_id: int
    product_name: str
    quantity: int
    price_per_unit: float

# Order → backend sends order info:

from datetime import datetime

class Order(BaseModel):
    id: int
    customer_id: int
    product_name: str
    quantity: int
    price_per_unit: float
    total_price: float
    order_date: datetime

    
    model_config = {"from_attributes": True}



# InvoiceCreate
class InvoiceCreate(BaseModel):
    order_id: int
    invoice_number: str
    amount: float

# Invoice
class Invoice(BaseModel):
    id: int
    order_id: int
    invoice_number: str
    amount: float
    generated_date: datetime

    
    model_config = {"from_attributes": True}


from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class PendingUpdateBase(BaseModel):
    customer_id: int
    new_email: Optional[str] = None
    new_phone: Optional[str] = None
    otp: str
    expires_at: datetime

class PendingUpdateCreate(PendingUpdateBase):
    pass

class PendingUpdate(PendingUpdateBase):
    id: int
    created_at: datetime

    
    model_config = {"from_attributes": True}


