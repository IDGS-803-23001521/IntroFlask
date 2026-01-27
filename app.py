from flask import Flask , render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect

import forms

app = Flask(__name__)
app.secret_key='clave secreta'
csrf=CSRFProtect()

@app.route('/index')
def index():
    titulo="IDGS803-Flask"
    lista=['Pedro', 'Mario', 'Juan']
    return render_template('index.html', titulo=titulo, lista=lista)

@app.route('/alumnos')
def alumnos():
    return render_template('alumnos.html')

@app.route('/usuarios', methods=['GET','POST'])
def usuarios():
    mat=0
    nom=''
    apa=''
    ama=''
    correo=''
    usuario_class=forms.UserForm(request.form)
    if request.method=='POST' and usuario_class.validate():
        mat=usuario_class.matricula.data
        nom=usuario_class.nombre.data
        apa=usuario_class.apaterno.data
        ama=usuario_class.amaterno.data
        correo=usuario_class.email.data
    
    return render_template('usuario.html', form=usuario_class, mat=mat, nom=nom, apa=apa, ama=ama, correo=correo )

@app.route('/hola')
def hola():return "Hello, Hola!"

@app.route("/user/<string:user>")
def user(user):
    return f"Hello, {user}!"

@app.route("/numero/<int:n>")
def numero(n):
    return f"El numero es: {n}"

@app.route("/user/<int:id>/<string:username>")
def username(id,username):
    return f"<h1>¡Hola, {username}! Tu ID es: {id}"

@app.route("/suma/<float:n1>/<float:n2>")
def suma(n1,n2):
    return f"<h1>La suma es: {n1+n2}</h1>"

@app.route("/default/")
@app.route("/default/<string:parm>")
def func(param="juan"):
    return f"<h1>¡Hola, {param}!</h1>"

@app.route("/operas")
def operas():
    return '''
        <form>
            <label for="name">Name:</label>
            <input type="text" id="name" name="name" required>

            <label for="name">apaterno:</label>
            <input type="text" id="name" name="name" required>
        </form>

        '''

@app.route('/operasBas', methods=['GET','POST'])
def operas1():
    res=0
    if request.method == 'POST':
        n1=request.form.get('n1')
        n2=request.form.get('n2')
        if request.form.get('operacion')=='sumar':
            res=float(n1)+float(n2)
        if request.form.get('operacion')=='resta':
            res=float(n1)-float(n2)
        if request.form.get('operacion')=='multiplicar':
            res=float(n1)*float(n2)
        if request.form.get('operacion')=='dividir':
            res=float(n1)/float(n2)
    
    return render_template('operasBas.html', resultado=res)

if __name__ == '__main__':
    csrf.init_app(app)
    app.run(debug=True)
