from flask import render_template
from .forms import LoginForm
# from app import myapp_obj
from flask import current_app as myapp_obj

from app import db
from .models import User

@myapp_obj.route('/')
# view functions
def hello():
    return '<h1>hello world</h1>'

# http://127.0.0.1:5000/members/Carlos/
@myapp_obj.route('/members/<string:naame>/')
def member(naame):
    return naame

@myapp_obj.route('/morn')
def morning():
    return 'Good Morning!'

@myapp_obj.route('/login')
def login():
    form = LoginForm()
    abc = {'name':'carlos'}
    return render_template('login.html', users=abc, form=form)

@myapp_obj.route('/calling_db')
def calling_db():
	log_lines = []

	user1 = User(username="mareli", password="mareli", email="mareli@mareli.com")
	user2 = User(username="john", password="john", email="john@john.com")

	db.session.add(user1)
	db.session.add(user2)
	db.session.commit()

	log_lines.append("Added users: mareli@mareli.com and john@john.com")

	email_to_find = "mareli@mareli.com"
	found_user = User.query.filter_by(email=email_to_find).first()

	if found_user:
		log_lines.append(
			f"Found user {found_user.username} with email {found_user.email} (id={found_user.id})"
		)
	else:
		log_lines.append(f"Did not find user with email {email_to_find}")

	if found_user:
		db.session.delete(found_user)
		db.session.commit()
		log_lines.append(f"Deleted user with email {email_to_find}")

	return "<br>".join(log_lines)
