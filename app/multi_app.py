from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
from database import make_connection, execute_query
import logging

logging.basicConfig(filename='logs/app.log', level=logging.INFO)

#load_dotenv()

app = Flask(__name__)

@app.route("/")
def landing_page():
    todo_list = execute_query(query='SELECT title FROM todos ORDER BY date_created DESC')
    return render_template('landing.html', todos=todo_list)

@app.route("/add_item", methods=['GET'])
def submit_item():
    return render_template('add_item.html') 

@app.route("/add_item", methods=['POST'])
def add_item():
    # Read title from the form
    title = request.form.get("title")
    # Submit todo item to database
    execute_query(query='INSERT INTO todos (title) VALUES (%s)', params=(title,), select=False)
    # Redirect user back to landing page with todo list
    return redirect(url_for('landing_page'))

@app.route("/delete_item", methods=['GET'])
def select_item():
    todo_list = execute_query(query='SELECT title FROM todos ORDER BY date_created DESC')
    return render_template('delete_item.html', todos=todo_list)

@app.route("/delete_item", methods=['POST'])
def delete_item():
    # Read title from the form
    title = request.form.get("title")
    # Delete todo item from database
    execute_query(query='DELETE FROM todos WHERE title = %s', params=(title,), select=False)
    return redirect(url_for('landing_page'))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)