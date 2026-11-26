from auth import create_session, delete_session, verify_password
from models import Note, Session, User

# router est le routeur HTTP fourni par l'application hôte.


@router.post('/login')
def login(email, password):
    user = User.find_by_email(email)
    if user is None or not verify_password(password, user.password_hash):
        return {'error': 'Identifiants invalides'}, 401

    token = create_session(user.id)
    return {'session_token': token}, 201


@router.post('/logout')
def logout(session_token):
    delete_session(session_token)
    return None, 204


@router.get('/notes')
def notes(session_token):
    session = Session.find_by_token(session_token)
    if session is None:
        return {'error': 'Session inconnue'}, 401

    return Note.find_by_user(session.user_id), 200
