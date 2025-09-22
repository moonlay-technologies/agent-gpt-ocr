from flask import Blueprint
from app.services import home_service , ocr_service

bp = Blueprint("routes", __name__)

bp.add_url_rule('/', 'home', home_service.index, methods=['GET'])

bp.add_url_rule('/ocr-ktp', 'ocr-ktp', ocr_service.ocr_ktp, methods=['POST'])
bp.add_url_rule('/ocr-ijazah', 'ocr-ijazah', ocr_service.ocr_ijazah, methods=['POST'])