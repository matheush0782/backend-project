from app import create_app, db
from app.models.user import User

app = create_app()

with app.app_context():
    db.create_all()

    admin = User.query.filter_by(email="admin@email.com").first()

    if admin is None:
        admin = User(
            nome="Administrador",
            email="admin@email.com",
            senha="admin123",
            tipo_usuario="admin"
        )
        db.session.add(admin)
    else:
        admin.tipo_usuario = "admin"
        admin.senha = "admin123"

    db.session.commit()

    print("Administrador criado/atualizado com sucesso!")