from chalice import Blueprint
from chalicelib.utils.get_record_by_id import get_record_by_id

extra_routes_records = Blueprint(__name__)

@extra_routes_records.route('/records/{record_id}')
def records(record_id):
    record = get_record_by_id(record_id=int(record_id))
    return {'response': record}