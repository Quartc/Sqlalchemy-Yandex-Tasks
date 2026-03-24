from flask import Flask, render_template, request, redirect, url_for
from data import db_session
from data.users import User
from data.jobs import Jobs
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'

@app.route('/')
@app.route('/index')
def main():
    db_session.global_init("db/mars_explorer.db")
    db_sess = db_session.create_session()
    answer = []
    for jobss in db_sess.query(Jobs).all():
        for cap in db_sess.query(User).filter(User.id == jobss.team_leader).all():
            if jobss.is_finished:
                fs = 'finished'
            else:
                fs = 'Is not finished'
            answer.append([f"{jobss.job}", f"{cap.name} {cap.surname}", f"{jobss.work_size} hours", f"{jobss.collaborators}", fs])
    return render_template('dbshow.html', work_list=answer)


@app.route('/register', methods=['POST', 'GET'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    if request.method == 'POST':
        if request.form['password'] == request.form['password2']:
            db_session.global_init("db/mars_explorer.db")
            db_sess = db_session.create_session()
            user = User()
            user.name = request.form['name']
            user.surname = request.form['surname']
            user.age = request.form['age']
            user.position = request.form['position']
            user.speciality = request.form['speciality']
            user.address = request.form['address']
            user.email = request.form['login']
            user.hashed_password = request.form['password']
            db_sess.add(user)
            db_sess.commit()
            return render_template('register.html', msg = "success!")
        else:
            return render_template('register.html', msg = "Passwords must match!!! Fill the form again pls.")
            
            
            
def main():
    """
    db_session.global_init("db/mars_explorer.db")
    db_sess = db_session.create_session()
    
    user = User()
    user.surname = "Scott"
    user.name = "Ridley"
    user.age = 21
    user.position = "captain"
    user.speciality = "research engineer"
    user.address = "module_1"
    user.email = "scott_chief@mars.org"
    user.hashed_password = "cap"
    user.modified_date = datetime.now()
    db_sess.add(user)
    
    user = User()
    user.surname = "Whotson"
    user.name = "Jhon"
    user.age = 19
    user.position = "spaceship expert"
    user.speciality = "NASA engineer"
    user.address = "module_2"
    user.email = "jhon_hello@mars.org"
    user.hashed_password = "Qwerty-123"
    user.modified_date = datetime.now()
    db_sess.add(user)
    
    user = User()
    user.surname = "Nazarov"
    user.name = "Nikita"
    user.age = 16
    user.position = "Programmer"
    user.speciality = "software engineer"
    user.address = "Penza"
    user.email = "N222580@mars.org"
    user.hashed_password = "NoName"
    user.modified_date = datetime.now()
    db_sess.add(user)
    
    db_sess.commit()
    
    job = Jobs()
    job.team_leader = 1
    job.job = "deployment of residential modules 1 and 2"
    job.work_size = 15
    job.collaborators = "2, 3"
    job.start_date = datetime.now()
    job.end_date = None
    job.is_finished = False
    
    db_sess.add(job)
    db_sess.commit()
    

    """
    app.run(host='0.0.0.0', port='5000', debug=True)
    
    
if __name__ == '__main__':
    main()