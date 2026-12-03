from fastapi import FastAPI, APIRouter
from Invoices.models import Invoice
from Invoices.datastore import invoices

router = APIRouter(prefix= "/invoices")

@router.get("")
def get_invoices():
    return invoices

@router.get("/{invoice_id}")
def get_invoice(invoice_id: int):
    return invoices.get(invoice_id, {"error": "invoice not found"})

@router.post("/{invoice_id}")
def create_invoice(invoice_id: int, invoice: Invoice):
    invoices[invoice_id] = invoice
    return {"message": "Invoice added", "invoice": invoice}

@router.put("/{invoice_id}")
def update_invoice(invoice_id: int, invoice: Invoice):
    if invoice_id not in invoices:
        return {"error": "Invoice not found"}

    invoices[invoice_id] = invoice
    return {"message": "invoice updated", "invoice": invoice}

@router.delete("/{invoice_id}")
def delete_invoice(invoice_id: int):
    if invoice_id not in invoices:
        return {"error": "invoice not found"}

    del invoices[invoice_id]
    return {"message": "invoice deleted"}