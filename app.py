import firebase_admin
from flask import Flask
from firebase_admin import credentials, firestore, db

cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred, {'databaseURL': 'https://layne-30c70-default-rtdb.firebaseio.com/'}) 
# db = firestore.client()

app = Flask(__name__)

@app.route('/')
def hello_world():
	print("Hello world!")
	return "Hello world!"

@app.route('/add_to_database')
def add_to_database():
	ref = db.reference('users') 
	user_data = {
		'name': 'Ada Lovelace',
		'email': 'ada@example.com'
	}
	ref.child('alovelace').set(user_data) 
	
	return "Added stuff to the database."

if __name__ == '__main__':
	app.run(debug=True)
