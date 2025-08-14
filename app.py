from flask import Flask,render_template,redirect,request 
from supabase import create_client, Client 
url="https://btcompmgooojsiwrhhkg.supabase.co"
key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJ0Y29tcG1nb29vanNpd3JoaGtnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ5MTkzMjMsImV4cCI6MjA3MDQ5NTMyM30.CBNxW0LVNdsOp4Ep5YHhDOvFWdPcYy69H7Jl8NJzC04"
supabase: Client = create_client(url, key) 
app = Flask(__name__) 
@app.route('/') 
def index(): 
    data = supabase.table('students').select('*').execute() 
    students = data.data 
    return render_template("index.html", students=students) 
 
@app.route('/add_student', methods=['POST']) 
def add_student(): 
    name = request.form['name'] 
   
    supabase.table('students').insert({ 
'name': name,  

}).execute() 
    return redirect('/') 
 
@app.route('/delete_student/<int:id>') 
def delete_student(id): 
    supabase.table('students').delete().eq('id', id).execute() 
    return redirect('/') 
 
@app.route('/edit_student/<int:id>',methods=['GET']) 
def edit_student(id): 
    student = "data".data
    supabase.table('students').select('*').eq('id',id).single().execute().data 
    return render_template("edit.html", student=student) 
 
@app.route('/update_student/<int:id>', methods=['POST']) 
def update_student(id): 
    name = request.form['name'] 
    
    supabase.table('students').update({ 
        'name': name, 
        
    }).eq('id', id).execute() 
    return redirect('/') 
if __name__ == "__main__": 
    app.run(debug=True)