import firebase_admin
from flask import Flask
from firebase_admin import credentials
from firebase_admin import firestore

cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred) 
db = firestore.client()

app = Flask(__name__)

@app.route('/')
def hello_world():
	print("Hello world!")
	return "Hello world!"

@app.route('/add_to_database')
def add_to_database():
	doc_ref = db.collection("users").document("alovelace")
	doc_ref.set({"first": "Ada", "last": "Lovelace", "born": 1815})
	
	doc_ref = db.collection("users").document("aturing")
	doc_ref.set({"first": "Alan", "middle": "Mathison", "last": "Turing", "born": 1912})
	
	users_ref = db.collection("users")
	docs = users_ref.stream()
	
	for doc in docs:
		print(f"{doc.id} => {doc.to_dict()}")
	
	return "Added stuff to the database."

if __name__ == '__main__':
	app.run(debug=True)
