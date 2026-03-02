from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jobs.db'
db = SQLAlchemy(app)

# 1. Define the Database Model
class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), default='Applied')
    match_score = db.Column(db.String(10)) 
    top_skills = db.Column(db.String(200)) 

# Create the database
with app.app_context():
    db.create_all()

# 2. Mock AI function (We can upgrade this to real Gemini later!)
def analyze_job_with_ai(description):
    return "88%", "Python, AI Models, Automation"

# 3. Routes
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        company = request.form['company']
        title = request.form['title']
        description = request.form['description']
        score, skills = analyze_job_with_ai(description)
        
        new_job = Job(company=company, title=title, match_score=score, top_skills=skills)
        db.session.add(new_job)
        db.session.commit()
        return redirect('/')
        
    jobs = Job.query.all()
    return render_template('index.html', jobs=jobs)

@app.route('/delete/<int:id>')
def delete(id):
    job = Job.query.get_or_404(id)
    db.session.delete(job)
    db.session.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)