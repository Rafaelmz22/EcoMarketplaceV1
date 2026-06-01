from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'dev-secret'

# Simple in-memory users store for demo
users = {
    'admin': {'name': 'Admin', 'password': 'password'},
    'admin@example.com': {'name': 'Admin', 'password': 'password'},
    'user@example.com': {'name': 'Admin', 'password': 'password'}
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = users.get(email)
        if user and user.get('password') == password:
            session['user'] = email
            session['user_name'] = user.get('name')
            return redirect(url_for('index'))
        else:
            error = 'Credenciales inválidas'
            return render_template('login.html', error=error, email=email)
    return render_template('login.html', error=None, email='')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm = request.form.get('confirm')
        if not name or not email or not password:
            error = 'Por favor completa todos los campos'
            return render_template('register.html', error=error, name=name, email=email)
        if password != confirm:
            error = 'Las contraseñas no coinciden'
            return render_template('register.html', error=error, name=name, email=email)
        if email in users:
            error = 'El correo ya está registrado'
            return render_template('register.html', error=error, name=name, email='')
        users[email] = {'name': name, 'password': password}
        session['user'] = email
        session['user_name'] = name
        return redirect(url_for('index'))
    return render_template('register.html', error=None, name='', email='')

@app.route('/productos')
def productos():
    return render_template('productos.html')

@app.route('/tienda/<vendor_id>')
def tienda(vendor_id):
    vendors_data = {
        'verde-organico': {'name': 'Verde Orgánico', 'icon': '🌱', 'category': 'Alimentos Orgánicos'},
        'belleza-natural': {'name': 'Belleza Natural', 'icon': '🧴', 'category': 'Cuidado Personal'},
        'hogar-eco': {'name': 'Hogar Eco', 'icon': '🏠', 'category': 'Artículos para el Hogar'},
        'artesanias-del-sur': {'name': 'Artesanías del Sur', 'icon': '🎨', 'category': 'Artesanías'},
        'cafe-sostenible': {'name': 'Café Sostenible', 'icon': '☕', 'category': 'Alimentos Especiales'},
        'moda-etica': {'name': 'Moda Ética', 'icon': '👗', 'category': 'Ropa y Accesorios'}
    }
    vendor = vendors_data.get(vendor_id)
    return render_template('tienda.html', vendor=vendor, vendor_id=vendor_id)

@app.route('/vendedores')
def vendedores():
    return render_template('vendedores.html')

@app.route('/carrito')
def carrito():
    return render_template('carrito.html')

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    session.pop('user_name', None)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
