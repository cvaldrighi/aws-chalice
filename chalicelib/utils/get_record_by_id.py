from chalicelib.data.datas import DATA_RECORDS

def get_record_by_id(record_id):
    for record in DATA_RECORDS:
        if record["id"] == record_id:
            return record
        
    return "record not found"