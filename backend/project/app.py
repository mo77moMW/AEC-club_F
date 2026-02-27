from flask import Flask,request,jsonify
from flask_cors import CORS
from models import db,TouForms,submtForm
import json

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///aec_database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# أضف PUT و DELETE و PATCH للقائمة المسموحة
CORS(app, resources={r"/*": {"origins": "*"}}, methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"], allow_headers=["Content-Type"])
@app.route('/')
def Home():
    return("<h1>my name is mohammed</h1>")
@app.route("/api/AEC",methods=['POST','OPTIONS'])
def createForm():
   
    if request.method == 'OPTIONS':
        return '', 200
    

    data = request.json
    try:
        
        newlable=data.get("allabel")
        newtitle=data.get("altitle")
        newdesc=data.get("aldesc")
        newurl=data.get("alurl")
        fields_json = json.dumps(newlable)

        new_form=TouForms(url=newurl,desc=newdesc,title=newtitle,fields=fields_json)

        db.session.add(new_form)
        db.session.commit()

        return jsonify({"message": "Done",
                        "status" :"success",
                        "form_id":new_form.id}), 201

    except Exception as e:
        db.session.rollback()
        print("Detailed Error:", str(e))
        return jsonify({"error":str(e)}),500

@app.route("/api/Form/<string:url>",methods=['GET'])
def form(url):
    forms=TouForms.query.filter_by(url=url).first()

    output=[]
    if forms is None:
        return jsonify({"error":"NOT Found"}),404
       
    return jsonify({
            "id": forms.id,
            "title": forms.title,
            "desc":forms.desc,
            "fields": json.loads(forms.fields)})

    
@app.route("/api/Form/<string:url>",methods=['POST'])
def submitform(url):
    data=request.json
    f=TouForms.query.filter_by(url=url).first()

    try:
        answer_json=json.dumps(data)
        

        new_form=submtForm(fields=f.fields,desc=f.desc,url=f.url,title=f.title,answer=answer_json)

        db.session.add(new_form)
        db.session.commit()

        return jsonify({"message": "Successfully submitted", "status": 201}), 201

    except Exception as e:
        db.session.rollback()
        print("ERROOR: ",str(e))
        return jsonify({"error":str(e)}),500
 
@app.route("/api/formlist",methods=['GET'])
def formlist():
    forms=TouForms.query.all()
     
    output=[] 
    for i in forms:
        output.append({
            "id": i.id,
            "title":i.title,
            "desc":i.desc,
            "is_active":i.is_active,
            "url":i.url
        })
    return jsonify(output),200

@app.route("/api/formlist/<string:url>",methods=['GET'])
def answer(url):
    f=submtForm.query.filter_by(url=url).all()
    print("mohammed")

    output=[] 
    if f is None:
        return jsonify({"error":"NOT Found"}),404
    
    for i in f :
        output.append({
            "id": i.id,
            "title": i.title,
            "desc": i.desc,
            "url":i.url,
            "questions": json.loads(i.fields) if i.fields else [],
            "answer": json.loads(i.answer)})
    
       
    return jsonify(output),200

@app.route("/api/formlist/o/<int:id>",methods=['PUT'])

def view(id):

    f=TouForms.query.get(id)
    
    if f is None:

     return jsonify({"error": "Form not found"}), 404
    try:
        f.is_active=not f.is_active
        db.session.commit()
       

        return jsonify({
            "massge":"done",
            "new":f.is_active
        }),200
    except  Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500



@app.route("/api",methods=['GET'])
def all():
    f=TouForms.query.all()

    output=[] 
    if f is None:
        return jsonify({"error":"NOT Found"}),404
    
    for i in f :
        output.append({
            "id": i.id,
            "title": i.title,
            "desc": i.desc,
            "url":i.url,
            "is_active":i.is_active,
            "questions": json.loads(i.fields) if i.fields else []
           })
    print(output)
       
    return jsonify(output),200

if __name__ =='__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)