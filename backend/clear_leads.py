from app import app
from db import db
from models import Lead, Message

CONFIRM_PHRASE = "delete all leads"

typed = input(
    f'This will permanently delete ALL leads and messages.\n'
    f'Type "{CONFIRM_PHRASE}" to confirm: '
)

if typed.strip().lower() != CONFIRM_PHRASE:
    print("Confirmation text didn't match — aborted, nothing deleted.")
else:
    with app.app_context():
        Message.query.delete()
        Lead.query.delete()
        db.session.commit()
        print("Leads & Messages deleted.")