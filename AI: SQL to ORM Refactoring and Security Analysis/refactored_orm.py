from sqlalchemy import create_engine, String
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class User(Base):
    """Declarative model mapping Python objects to the users table."""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"User(id={self.id!r}, username={self.username!r}, email={self.email!r})"


# Connection string: swap the prefix to change database (e.g. sqlite:///example.db)
engine = create_engine("mysql+mysqlconnector://root:yourpassword@localhost/example_db")
SessionLocal = sessionmaker(bind=engine)


def create_tables():
    Base.metadata.create_all(engine)


def create_user(session, username, email):
    if not username or not email:
        print("Username and email are required.")
        return None
    user = User(username=username, email=email)
    try:
        session.add(user)
        session.commit()
        print(f"User '{username}' created successfully.")
        return user
    except IntegrityError:
        session.rollback()
        print("Error creating user: username or email already exists.")
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error creating user: {e}")


def get_user_by_username(session, username):
    return session.query(User).filter_by(username=username).first()


def update_user_email(session, username, new_email):
    user = get_user_by_username(session, username)
    if user is None:
        print(f"User '{username}' not found.")
        return
    try:
        user.email = new_email
        session.commit()
        print(f"Email updated for '{username}'.")
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error updating email: {e}")


def delete_user(session, username):
    user = get_user_by_username(session, username)
    if user is None:
        print(f"User '{username}' not found.")
        return
    try:
        session.delete(user)
        session.commit()
        print(f"User '{username}' deleted.")
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error deleting user: {e}")


def list_users(session):
    return session.query(User).all()


if __name__ == "__main__":
    create_tables()
    with SessionLocal() as session:
        create_user(session, "axel", "axel@example.com")
        print(get_user_by_username(session, "axel"))
        update_user_email(session, "axel", "axel.new@example.com")
        print(list_users(session))
        delete_user(session, "axel")
