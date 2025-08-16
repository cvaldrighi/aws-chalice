from chalicelib.data.datas import DATA_USERS

def get_user_by_id(user_id):
    for user in DATA_USERS:
        if user["id"] == user_id:
            return user
        
    return "user not found"