from flask import jsonify, request, Response, send_file

from app.utils import response 
from app.usecases.ocr_use_case import OCRUseCase
from marshmallow import Schema, fields, validate
import base64
import requests
from pdf2image import convert_from_bytes
from io import BytesIO


def ocr_ktp():
    try:
        data = request.get_json()

        schema = Schema.from_dict({
            "image_url": fields.String(required=True),
        })()

        errors = schema.validate(data)

        if errors:
            return response(errors=errors), 400 

        image_data = []
        image_url = data.get("image_url")

        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            }

            image_response = requests.get(image_url, headers=headers)
            content_type = image_response.headers.get('Content-Type')

            if content_type == 'application/pdf':
                try:
                    pdf_images = convert_from_bytes(image_response.content)
                    if not pdf_images:
                        return response(errors={"image_url": ["PDF conversion failed. No images found in the PDF."]}), 400
                    # Convert the first page of the PDF to bytes

                    for pdf_image in pdf_images:
                        image_buffer = BytesIO()
                        pdf_image.save(image_buffer, format='JPEG')
                        image_data.append(image_buffer.getvalue())

                except Exception as e:
                    return response(errors={"image_url": [f"PDF conversion error: {str(e)}"]}), 400
            else:
                image_response.raise_for_status()
                image_data.append(image_response.content)
        except requests.RequestException as e:
            return response(errors={"image_url": [f"Failed to download image: {str(e)}"]}), 400

        
        for i in range(len(image_data)):
            if isinstance(image_data[i], bytes):
                image_base64 = base64.b64encode(image_data[i]).decode('utf-8')

                use_case = OCRUseCase()

                extract_data = use_case.ktp_extraction(image_base64=image_base64)

                if extract_data['name'] != '':
                    return response(extract_data, None, status="success", message="KTP extracted successfully")
        
        return response([], None, status="error", message="KTP not found in the file")
    except Exception as e:
        return response([], None, status="error", message=f"An error occurred: {str(e)}")


def ocr_ijazah():
    try:
        data = request.get_json()

        schema = Schema.from_dict({
            "image_url": fields.String(required=True),
        })()

        errors = schema.validate(data)

        if errors:
            return response(errors=errors), 400 

        image_data = []
        image_url = data.get("image_url")

        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            }

            image_response = requests.get(image_url, headers=headers)
            content_type = image_response.headers.get('Content-Type')

            if content_type == 'application/pdf':
                try:
                    pdf_images = convert_from_bytes(image_response.content)
                    if not pdf_images:
                        return response(errors={"image_url": ["PDF conversion failed. No images found in the PDF."]}), 400
                    # Convert the first page of the PDF to bytes

                    for pdf_image in pdf_images:
                        image_buffer = BytesIO()
                        pdf_image.save(image_buffer, format='JPEG')
                        image_data.append(image_buffer.getvalue())

                except Exception as e:
                    return response(errors={"image_url": [f"PDF conversion error: {str(e)}"]}), 400
            else:
                image_response.raise_for_status()
                image_data.append(image_response.content)
        except requests.RequestException as e:
            return response(errors={"image_url": [f"Failed to download image: {str(e)}"]}), 400

        
        for i in range(len(image_data)):
            if isinstance(image_data[i], bytes):
                image_base64 = base64.b64encode(image_data[i]).decode('utf-8')

                use_case = OCRUseCase()

                extract_data = use_case.ijazah_extraction(image_base64=image_base64)

                if extract_data['nomor_ijazah'] != '':
                    return response(extract_data, None, status="success", message="Ijazah extracted successfully")
        
        return response([], None, status="error", message="Ijazah not found in the file")
    except Exception as e:
        return response([], None, status="error", message=f"An error occurred: {str(e)}")