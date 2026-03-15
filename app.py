from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'flask_crud'

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    return render_template('index.html', users=users)

@app.route('/add',methods = ['POST'])
def addUser():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        address = request.form['address']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users (name,age,address) VALUES (%s,%s,%s)",(name,age,address))
        mysql.connection.commit()
        return redirect(url_for('index'))
    
@app.route('/edit/<int:id>' , methods = ['POST','get'])
def edit(id): 
    cur = mysql.connection.cursor()
    if request.method == 'POST':
        newname = request.form['name'] 
        newage = request.form['age']
        newaddress = request.form['address']

        cur.execute("UPDATE users SET name = %s, age = %s , address = %s WHERE id = %s", (newname,newage,newaddress, id))
        mysql.connection.commit()
        return redirect(url_for('index'))
    
    cur.execute("SELECT * FROM users WHERE id = %s" , (id,)) 
    user = cur.fetchone()
    return render_template('enteruser.html',user=user)   

@app.route('/delete/<int:id>' , methods = ['GET'])
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM users WHERE id = %s" , (id,))
    mysql.connection.commit()
    return redirect(url_for('index'))


    



        

app.run(debug=True)