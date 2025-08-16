import boto3
from chalice import Blueprint
from chalicelib.utils.get_user_by_id import get_user_by_id

extra_routes_users = Blueprint(__name__)

ssm = boto3.client('ssm')
chave_teste = ssm.get_parameter(Name='chave_teste', WithDecryption=True)
chave_teste = chave_teste['Parameter']['Value']

@extra_routes_users.route('/users/{user_id}')
def users(user_id):
    user = get_user_by_id(user_id=int(user_id))
    return {'response': user}

@extra_routes_users.route('/ssm')
def ssm_parameter():
    return {'response': chave_teste}