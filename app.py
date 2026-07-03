# inisialisasi library
from flask import Flask, request,jsonify,make_response
from flask_restful import Resource, Api
from flask_cors import CORS
from werkzeug.security import check_password_hash,generate_password_hash
 
# import library flask sqlalchemy
from flask_sqlalchemy import SQLAlchemy
import os

# inisialisasi object library
app = Flask(__name__)

# inisiasai objek flask restful
api = Api(app)

# inisiasi object flask cors
CORS(app)

# inisialisasi object flask sqlalchemy
db = SQLAlchemy(app)

# mongkonfigurasi dulu database
basedir = os.path.dirname(os.path.abspath(__file__))
database = "sqlite:///" + os.path.join(basedir, "db.sqlite")
app.config["SQLALCHEMY_DATABASE_URI"] = database
app.config['SECRET_KEY'] = "bukan rahasia"
# import PyJWT
import jwt 
import datetime 

# import library untuk membuat decorator
from functools import wraps
# Membuat database model

class ModelDatabase(db.Model):
    # membuat field/kolom
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    password = db.Column(db.String(100))
    nama = db.Column(db.String(100))
    umur = db.Column(db.Integer)
    alamat = db.Column(db.TEXT) # field tambahan

    # membuat mothode untuk menyimpan data agar lebih simple
    def save(self):
        try:
            db.session.add(self)
            db.session.commit()
            return True
        except:
            return False


# mencreate database
db.create_all()

# inisiasi variabel kosong bertipe dictionary
identitas = {}

# decorator untuk kunci endpoint / authentikasi
def token_required(f):
    @wraps(f)
    def decorator(*args, **kwargs):
        # token akan diparsing melalui parameter di endpoint
        token = request.args.get('token')

        # cek token ada atau tidak
        if not token:
            return make_response(jsonify({"msg":"tokennya nggak ada bro"}), 404)

        # decode token yang diterima 
        try:
            output = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
        except:
            return make_response(jsonify({"msg":"token tidak benar / invalid"}))
        return f(*args, **kwargs)
    return decorator 
# halaman yang tidak di-protected / semua user bebas mengakses
class HomePage(Resource):
    def get(self):
        return jsonify({"msg":"ini adalah halaman umum/public"})
# Halaman yang di-protected 
class Dashboard(Resource):
    # menambahkan decorator untuk mengunci halaman ini
    @token_required
    def get(self):
        return jsonify({"msg":"ini adalah halaman dashboard, butuh login untuk mengaksesnya dan anda telah berhasil login"})

#1 Membuat endpoint untuk login
class LoginUser(Resource):
    def post(self):
        # butuh multipart form untuk transmisi data
        username = request.form.get('username')
        password = request.form.get('password')
        
        # membuat kondisi pengecekan password di database
        user= ModelDatabase.query.filter_by(username=username).first()
        if not user or not check_password_hash(user.password, password):
            return jsonify({"msg":"login gagal"})
        
        token = jwt.encode(
                {
                    "username":username, 
                    "exp":datetime.datetime.utcnow() + datetime.timedelta(minutes=10)
                }, app.config['SECRET_KEY'], algorithm="HS256"
            )
        return jsonify({
                "token":token,
                "msg":"Anda berhasil login !"
            })
# Membuat class untuk restfull 
class ResourceUser(Resource):
    @token_required
    def get(self):
        # menampilkan data dari database sqlite
        query = ModelDatabase.query.all()

        # melakukan iterasi pada modelDatabase dengan teknik 
        output = [
            {
                "id":data.id,
                "username":data.username, 
                "password":data.password, 
                "nama":data.nama, 
                "umur":data.umur, 
                "alamat":data.alamat
            } 
            for data in query
        ]

        response = {
            "code" : 200, 
            "msg"  : "Query data sukses",
            "data" : output
        }

        return response, 200

    def post(self):
        #register
        username= request.form['username']
        password= request.form['password']
        dataNama = request.form["nama"]
        dataUmur = request.form["umur"]
        dataAlamat = request.form["alamat"]

        # masukan data ke dalam database model
        model = ModelDatabase(username=username,password=generate_password_hash(password),nama=dataNama, umur=dataUmur, alamat=dataAlamat)
        model.save()
        db.session.commit() 
        response = {
            "msg" : "Data berhasil dimasukan",
            "code": 200
        }

        return response, 200

    @token_required
    # delete all / hapus semua datanya
    def delete(self):
        # query all data
        query = ModelDatabase.query.all() # list / kumpulan data => iterasi/looping

        # looping
        for data in query:
            db.session.delete(data)
            db.session.commit()

        response = {
            "msg":"Semua data berhasil dihapus",
            "code":200
        }

        return response, 200
        
# membuat class baru untuk mengedit / menghapus data
class UpdateResource(Resource):
    @token_required
    def put(self, id):
        # konsumsi id itu untuk query di model databasenya
        # pilih data yang ingin diedit berdasarkan id yang dimasukan
        query = ModelDatabase.query.get(id)

        # form untuk pegeditan data
        editNama = request.form["nama"]
        editUmur = request.form["umur"]
        editAlamat = request.form["alamat"]

        # mereplace nilai yang ada di setiap field/kolom
        query.nama = editNama
        query.umur = editUmur
        query.alamat = editAlamat
        db.session.commit()

        response = {
            "msg" : "edit data berhasil",
            "code": 200
        }

        return response, 200

    # delete by id, bukan delete all
    @token_required
    def delete(self, id):
        queryData = ModelDatabase.query.get(id)

        # panggil methode untuk delete data by id
        db.session.delete(queryData)
        db.session.commit()

        response = {
            "msg" : "delete data berhasil",
            "code" : 200
        }
        return response, 200
# inisialisasi url / api 
# testing 
api.add_resource(HomePage, "/", methods=["GET"])
api.add_resource(Dashboard, "/api/dashboard", methods=["GET"])
api.add_resource(LoginUser, "/api/login", methods=["POST"])
api.add_resource(ResourceUser, "/api", methods=["GET", "POST", "DELETE"])
api.add_resource(UpdateResource, "/api/<id>", methods=["PUT", "DELETE"])

if __name__ == "__main__":
    app.run(debug=True, port=5005)
    

