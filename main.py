# # from fastapi import FastAPI, Depends, HTTPException
# # from sqlalchemy.orm import Session
# # from database import engine, get_db
# # import models, schemas

# # # Create all tables (optional - already created)
# # models.Base.metadata.create_all(bind=engine)

# # # Initialize FastAPI app
# # app = FastAPI(title="Order Management API", version="1.0")

# # # ===============================
# # #       CUSTOMER ENDPOINTS
# # # ===============================

# # @app.post("/customers", response_model=schemas.Customer)
# # def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
# #     db_customer = models.Customer(**customer.dict())
# #     db.add(db_customer)
# #     db.commit()
# #     db.refresh(db_customer)
# #     return db_customer


# # @app.get("/customers/{customer_id}", response_model=schemas.Customer)
# # def get_customer(customer_id: int, db: Session = Depends(get_db)):
# #     customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
# #     if not customer:
# #         raise HTTPException(status_code=404, detail="Customer not found")
# #     return customer


# # @app.get("/customers/", response_model=list[schemas.Customer])
# # def get_all_customers(db: Session = Depends(get_db)):
# #     return db.query(models.Customer).all()


# # # ===============================
# # #       ORDER ENDPOINTS
# # # ===============================

# # @app.post("/orders", response_model=schemas.Order)
# # def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
# #     total_price = order.quantity * order.price_per_unit
# #     db_order = models.Order(**order.dict(), total_price=total_price)
# #     db.add(db_order)
# #     db.commit()
# #     db.refresh(db_order)
# #     return db_order


# # @app.get("/orders/{order_id}", response_model=schemas.Order)
# # def get_order(order_id: int, db: Session = Depends(get_db)):
# #     order = db.query(models.Order).filter(models.Order.id == order_id).first()
# #     if not order:
# #         raise HTTPException(status_code=404, detail="Order not found")
# #     return order


# # # ===============================
# # #       INVOICE ENDPOINTS
# # # ===============================

# # @app.post("/invoices", response_model=schemas.Invoice)
# # def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(get_db)):
# #     db_invoice = models.Invoice(**invoice.dict())
# #     db.add(db_invoice)
# #     db.commit()
# #     db.refresh(db_invoice)
# #     return db_invoice


# # @app.get("/invoices/{invoice_id}", response_model=schemas.Invoice)
# # def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
# #     invoice = db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()
# #     if not invoice:
# #         raise HTTPException(status_code=404, detail="Invoice not found")
# #     return invoice

####################################################################################################################################################################

# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session
# from database import engine, get_db
# import models, schemas
# from utils.invoice_generator import generate_invoice_pdf
# from email_generator import send_invoice_email
# from utils.otp_manager import generate_otp, verify_otp
# from utils.mailer import send_mail  # we’ll use your mailer to send OTPs


# # Create all tables (optional - already created)
# models.Base.metadata.create_all(bind=engine)

# # Initialize FastAPI app
# app = FastAPI(title="Order Management API", version="1.0")

# # ===============================
# #       CUSTOMER ENDPOINTS
# # ===============================

# @app.post("/customers", response_model=schemas.Customer)
# def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
#     db_customer = models.Customer(**customer.dict())
#     db.add(db_customer)
#     db.commit()
#     db.refresh(db_customer)
#     return db_customer


# @app.get("/customers/{customer_id}", response_model=schemas.Customer)
# def get_customer(customer_id: int, db: Session = Depends(get_db)):
#     customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
#     if not customer:
#         raise HTTPException(status_code=404, detail="Customer not found")
#     return customer


# @app.get("/customers/", response_model=list[schemas.Customer])
# def get_all_customers(db: Session = Depends(get_db)):
#     return db.query(models.Customer).all()

# @app.post("/send-otp")
# def send_otp(email: str):
#     """Generate and email an OTP for verification."""
#     otp = generate_otp(email)
#     subject = "Your OTP Verification Code"
#     body = f"Your OTP code is: {otp}\nIt’s valid for 5 minutes."
    
#     try:
#         send_mail(email, subject, body)
#         return {"message": f"OTP sent successfully to {email}"}
#     except Exception as e:
#         return {"error": f"Failed to send OTP: {e}"}


# @app.post("/verify-otp")
# def verify_user_otp(email: str, otp: int):
#     """Verify user-provided OTP."""
#     if verify_otp(email, otp):
#         return {"message": "OTP verified successfully!"}
#     return {"error": "Invalid or expired OTP."}


# # ===============================
# #       ORDER ENDPOINTS
# # ===============================

# @app.post("/orders", response_model=schemas.Order)
# def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
#     total_price = order.quantity * order.price_per_unit
#     db_order = models.Order(**order.dict(), total_price=total_price)
#     db.add(db_order)
#     db.commit()
#     db.refresh(db_order)
#     return db_order


# @app.get("/orders/{order_id}", response_model=schemas.Order)
# def get_order(order_id: int, db: Session = Depends(get_db)):
#     order = db.query(models.Order).filter(models.Order.id == order_id).first()
#     if not order:
#         raise HTTPException(status_code=404, detail="Order not found")
#     return order


# # ===============================
# #       INVOICE ENDPOINTS
# # ===============================

# @app.post("/invoices", response_model=schemas.Invoice)
# def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(get_db)):
#     # 1️⃣ Create the invoice entry in DB
#     db_invoice = models.Invoice(**invoice.dict())
#     db.add(db_invoice)
#     db.commit()
#     db.refresh(db_invoice)

#     # 2️⃣ Fetch related order & customer details
#     order = db.query(models.Order).filter(models.Order.id == db_invoice.order_id).first()
#     customer = db.query(models.Customer).filter(models.Customer.id == order.customer_id).first()

#     # 3️⃣ Generate the PDF
#     pdf_path = generate_invoice_pdf(db_invoice, customer)
#     print(f"✅ PDF generated at: {pdf_path}")

#     # 4️⃣ Send the email with attached PDF
#     send_invoice_email(
#         receiver_email=customer.email,
#         invoice_pdf=pdf_path,
#         subject=f"Invoice #{db_invoice.invoice_number}",
#         body=f"""
# Hello {customer.name},

# Thank you for your order!

# Your invoice (#{db_invoice.invoice_number}) has been generated successfully.
# Please find it attached as a PDF.

# Best regards,
# Order Management System
# """
#     )

#     # 5️⃣ Return invoice data as API response
#     return db_invoice


# @app.get("/invoices/{invoice_id}", response_model=schemas.Invoice)
# def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
#     invoice = db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()
#     if not invoice:
#         raise HTTPException(status_code=404, detail="Invoice not found")
#     return invoice



# from sqlalchemy import text

# @app.delete("/admin/reset-db")
# def reset_database(db: Session = Depends(get_db)):
#     """
#     Deletes all records from customers, orders, and invoices tables.
#     Safe to use during testing.
#     """
#     db.execute(text("DELETE FROM invoices;"))
#     db.execute(text("DELETE FROM orders;"))
#     db.execute(text("DELETE FROM customers;"))
#     db.commit()
#     return {"message": "All records deleted successfully."}


from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, get_db
import models, schemas
from utils.invoice_generator import generate_invoice_pdf
from utils.mail_invoice import send_invoice_email
from utils.otp_manager import generate_otp, verify_otp, send_otp_sms
from utils.mailer import send_mail
from sqlalchemy import text
from utils.mail_invoice import send_invoice_email


# Create all tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="Order Management API", version="1.0")

#      GLOBAL TEMP STORE FOR VERIFIED USERS
verified_users = set()


#       CUSTOMER ENDPOINTS

@app.post("/customers", response_model=schemas.Customer)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    # Ensure the user has verified OTP first
    if customer.email not in verified_users and (not customer.phone or customer.phone not in verified_users):
        raise HTTPException(status_code=403, detail="Please verify OTP before creating account.")

    # Add the verified customer
    db_customer = models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer


@app.get("/customers/{customer_id}", response_model=schemas.Customer)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@app.get("/customers/", response_model=list[schemas.Customer])
def get_all_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()


#       OTP ENDPOINTS (Email + SMS)

@app.post("/send-otp-email")
def send_otp_email(email: str):
    """Generate and email an OTP for verification."""
    otp = generate_otp(email)
    subject = "Your OTP Verification Code"
    body = f"Your OTP code is: {otp}\nIt’s valid for 5 minutes."
    try:
        send_mail(email, subject, body)
        return {"message": f"OTP sent successfully to {email}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send OTP email: {e}")


@app.post("/send-otp-sms")
def send_otp_via_sms(phone: str):
    """Generate and send OTP via SMS using Twilio."""
    try:
        result = send_otp_sms(phone)
        return {"message": f"OTP sent successfully to {phone}", "sid": result.get("sid")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send OTP SMS: {e}")


@app.post("/verify-otp")
def verify_user_otp(identifier: str, otp: int):
    """Verify OTP sent to email or phone."""
    if verify_otp(identifier, otp):
        verified_users.add(identifier)
        return {"message": "OTP verified successfully!"}
    raise HTTPException(status_code=400, detail="Invalid or expired OTP.")

from datetime import datetime, timedelta
from utils.mailer import send_mail
from utils.otp_manager import generate_otp, send_otp_sms
from models import PendingUpdate

#   CONTACT UPDATE (INDUSTRIAL-GRADE)

@app.post("/request-update-contact")
def request_contact_update(customer_id: int, new_email: str = None, new_phone: str = None, db: Session = Depends(get_db)):
    """
    Send OTP to new email or phone and store pending update in database.
    """
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if not new_email and not new_phone:
        raise HTTPException(status_code=400, detail="Provide at least one contact field to update.")

    identifier = new_email or new_phone
    otp = generate_otp(identifier)
    expires_at = datetime.utcnow() + timedelta(minutes=5)

    # Delete any previous pending update for same customer
    db.query(PendingUpdate).filter(PendingUpdate.customer_id == customer_id).delete()

    # Store new pending update
    new_pending = PendingUpdate(
        customer_id=customer_id,
        new_email=new_email,
        new_phone=new_phone,
        otp=str(otp),
        expires_at=expires_at
    )
    db.add(new_pending)
    db.commit()

    # Send OTP
    try:
        if new_email:
            subject = "OTP to Confirm Contact Info Update"
            body = f"Your OTP for updating contact info is: {otp}\nIt’s valid for 5 minutes."
            send_mail(new_email, subject, body)
        elif new_phone:
            send_otp_sms(new_phone)
        return {"message": f"OTP sent successfully to {identifier}. Please verify to confirm update."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send OTP: {e}")


@app.post("/verify-update-otp")
def verify_contact_update(customer_id: int, otp: str, db: Session = Depends(get_db)):
    """
    Verify OTP and update customer contact info in the database.
    """
    pending = db.query(PendingUpdate).filter(PendingUpdate.customer_id == customer_id).first()

    if not pending:
        raise HTTPException(status_code=400, detail="No pending update request found.")

    if pending.expires_at < datetime.utcnow():
        db.delete(pending)
        db.commit()
        raise HTTPException(status_code=400, detail="OTP expired. Please request again.")

    if pending.otp != otp:
        raise HTTPException(status_code=400, detail="Invalid OTP.")

    # Update customer info
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if pending.new_email:
        customer.email = pending.new_email
    if pending.new_phone:
        customer.phone = pending.new_phone

    db.commit()
    db.refresh(customer)

    # Clean up pending entry
    db.delete(pending)
    db.commit()

    return {"message": "Contact information updated successfully.", "updated_customer": customer}



#       ORDER ENDPOINTS

@app.post("/orders", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    total_price = order.quantity * order.price_per_unit
    db_order = models.Order(**order.dict(), total_price=total_price)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


@app.get("/orders/{order_id}", response_model=schemas.Order)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


#       INVOICE ENDPOINTS

@app.post("/invoices", response_model=schemas.Invoice)
def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(get_db)):
    # Create invoice entry
    db_invoice = models.Invoice(**invoice.dict())
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)

    # Fetch related order and customer
    order = db.query(models.Order).filter(models.Order.id == db_invoice.order_id).first()
    customer = db.query(models.Customer).filter(models.Customer.id == order.customer_id).first()

    # Generate the PDF invoice
    pdf_path = generate_invoice_pdf(db_invoice, customer)
    print(f"PDF generated at: {pdf_path}")

    # Send invoice email
    send_invoice_email(
        receiver_email=customer.email,
        invoice_pdf=pdf_path,
        subject=f"Invoice #{db_invoice.invoice_number}",
        body=f"""
Hello {customer.name},

Thank you for your order!

Your invoice (#{db_invoice.invoice_number}) has been generated successfully.
Please find it attached as a PDF.

Best regards,
Order Management System
"""
    )

    return db_invoice


@app.get("/invoices/{invoice_id}", response_model=schemas.Invoice)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice

#       Update ENDPOINT
@app.put("/customers/{customer_id}", response_model=schemas.Customer)
def update_customer(customer_id: int, updated_data: schemas.CustomerCreate, db: Session = Depends(get_db)):
    """
    Update customer contact info.
    Allows changing name, email, phone, and address.
    """
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    # Update fields
    for key, value in updated_data.dict().items():
        setattr(customer, key, value)

    db.commit()
    db.refresh(customer)
    return customer


#       ADMIN RESET ENDPOINT

@app.delete("/admin/reset-db")
def reset_database(db: Session = Depends(get_db)):
    """Deletes all records from customers, orders, and invoices tables."""
    db.execute(text("DELETE FROM invoices;"))
    db.execute(text("DELETE FROM orders;"))
    db.execute(text("DELETE FROM customers;"))
    db.commit()
    verified_users.clear()
    return {"message": "All records and verified users deleted successfully."}

