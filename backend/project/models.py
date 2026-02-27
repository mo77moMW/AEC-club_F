from flask_sqlalchemy import SQLAlchemy

db= SQLAlchemy()

class TouForms(db.Model):
    __tablename__="touforms"
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(150),nullable=False)
    is_active=db.Column(db.Boolean,default=False)
    url=db.Column(db.String(150),nullable=False)
    desc=db.Column(db.String(200),nullable=False)
    fields = db.Column(db.Text, nullable=False) 
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f'<Form {self.title}>'
    
class submtForm(db.Model):
    __tablename__="submtform"

    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(150),nullable=False)
    is_active=db.Column(db.Boolean,default=False)
    url=db.Column(db.String(150),nullable=False)
    desc=db.Column(db.String(200),nullable=False)
    fields = db.Column(db.Text, nullable=False) 
    answer=db.Column(db.Text,nullable=False)

    def __repr__(self):
        return f'<Form {self.title}>'
