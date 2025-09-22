from datetime import datetime
from flask import request, abort

import os

# app/utils.py
def response(data=None, pagination_info=None, status="success", message="Request successful", errors=None):
    if errors is not None:
        return {
            "status": "error",
            "message": "An error occurred",
            "errors": errors,
        }
    
    if pagination_info is None:
        return {
            "status": status,
            "message": message,
            "data": data,
        }
    
    return {
        "status": status,       
        "message": message,        
        "page": pagination_info["page"],
        "page_size": pagination_info["per_page"],
        "pages": pagination_info["pages"],
        "total": pagination_info["total"],
        "data": data,        
    }

def formatDate(date_string, from_format, to_format):
    date_object = datetime.strptime(date_string, from_format)
    formatted_date = date_object.strftime(to_format)
    return formatted_date

def ip_restriction():
    allowed_ips = os.getenv("ALLOWED_IPS", "")
    allowed_ips = [ip.strip() for ip in allowed_ips.split(",") if ip.strip()]
    client_ip = request.headers.get("X-Forwarded-For", request.remote_addr).split(",")[0].strip()
    if allowed_ips and client_ip not in allowed_ips:
        abort(403, description="Access denied: IP not allowed")