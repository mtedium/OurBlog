from flask import Flask
from apps import db, migrate
from apps.routes import register_routes

app = Flask(__name__)
app.config.from_object('config')

db.init_app(app)
migrate.init_app(app, db)

register_routes(app)


if __name__ == '__main__':
    app.run(debug=True)