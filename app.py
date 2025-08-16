from chalice import Chalice
from chalicelib.views.records.views import extra_routes_records
from chalicelib.views.users.views import extra_routes_users

app = Chalice(app_name='piloto')

app.register_blueprint(extra_routes_records)
app.register_blueprint(extra_routes_users)


