from flask import Flask, request, render_template_string, jsonify, session, redirect, flash
from flask_sqlalchemy import SQLAlchemy
import qrcode
from io import BytesIO
import base64
import uuid
from datetime import date, datetime
from datetime import timedelta
import re

app = Flask(__name__)
app.secret_key = 'qr-attendance-pro-2026-ultimate-design-key-xyz789'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance_pro.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), default='student')
    qr_code = db.Column(db.String(36), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.Date, default=date.today)
    class_name = db.Column(db.String(50), default='General')
    time = db.Column(db.DateTime, default=lambda: datetime.utcnow() + timedelta(hours=5, minutes=30))

# Initialize database
with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        demo_qr = str(uuid.uuid4())
        admin = User(username='admin', password='admin123', name='Super Admin', 
                    role='admin', qr_code=demo_qr)
        db.session.add(admin)
        db.session.commit()

# ULTIMATE GLASSMORPHISM UI TEMPLATE
PRO_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>QR Attendance Pro • 2026</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@200;300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" rel="stylesheet">
    <style>
        :root {
            --glass-bg: rgba(255, 255, 255, 0.05);
            --glass-border: rgba(255, 255, 255, 0.1);
            --glass-glow: rgba(255, 255, 255, 0.2);
            --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            --gradient-2: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            --gradient-3: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
            --shadow-lg: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
        }
        *{margin:0;padding:0;box-sizing:border-box;}
        body{font-family:'Inter',sans-serif;background:var(--gradient-1);min-height:100vh;overflow-x:hidden;position:relative;}
        .particles{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:0;}
        .particle{position:absolute;background:rgba(255,255,255,0.5);border-radius:50%;animation:float 20s infinite linear;}
        @keyframes float{0%{transform:translateY(100vh) rotate(0deg);opacity:0;}10%{opacity:1;}90%{opacity:1;}100%{transform:translateY(-100px) rotate(360deg);opacity:0;}}
        .container{max-width:1400px;margin:0 auto;padding:20px;position:relative;z-index:1;}
        .glass-card{background:var(--glass-bg);backdrop-filter:blur(25px);border:1px solid var(--glass-border);border-radius:24px;padding:40px;margin:20px 0;box-shadow:var(--shadow-lg);transition:all 0.4s ease;}
        .glass-card:hover{transform:translateY(-8px);box-shadow:0 35px 60px -12px rgba(0,0,0,0.3);}
        .navbar{background:rgba(255,255,255,0.08);backdrop-filter:blur(20px);border:1px solid var(--glass-border);border-radius:20px;padding:20px 30px;display:flex;justify-content:space-between;align-items:center;margin-bottom:30px;}
        .nav-brand{font-size:28px;font-weight:800;background:linear-gradient(135deg,#fff,#e0e7ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
        .nav-links a{color:rgba(255,255,255,0.9);text-decoration:none;padding:12px 24px;border-radius:50px;font-weight:500;transition:all 0.3s ease;}
        .nav-links a:hover{background:rgba(255,255,255,0.15);transform:translateY(-2px);}
        .form-group{margin:25px 0;}
        label{color:#fff;font-weight:600;font-size:15px;display:block;margin-bottom:12px;}
        input,select{width:100%;padding:18px 20px;border:none;border-radius:16px;background:rgba(255,255,255,0.95);font-size:16px;font-weight:500;box-shadow:0 8px 25px rgba(0,0,0,0.1);transition:all 0.3s ease;}
        input:focus,select:focus{outline:none;transform:translateY(-2px);box-shadow:0 20px 40px rgba(0,0,0,0.2);}
        .btn{background:var(--gradient-2);color:#fff;border:none;border-radius:16px;padding:20px 40px;font-size:16px;font-weight:700;cursor:pointer;width:100%;transition:all 0.4s ease;text-transform:uppercase;letter-spacing:1px;box-shadow:0 10px 30px rgba(79,172,254,0.4);}
        .btn:hover{transform:translateY(-5px) scale(1.02);box-shadow:0 25px 50px rgba(79,172,254,0.6);}
        .btn-secondary{background:var(--gradient-3);box-shadow:0 10px 30px rgba(67,233,123,0.4);}
        .dashboard-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:25px;margin:40px 0;}
        .stat-card{background:rgba(255,255,255,0.12);backdrop-filter:blur(20px);border:1px solid var(--glass-border);padding:35px;border-radius:20px;text-align:center;color:#fff;transition:all 0.4s ease;}
        .stat-card:hover{transform:translateY(-12px);}
        .stat-number{font-size:48px;font-weight:900;margin-bottom:12px;background:linear-gradient(135deg,#fff,#e0e7ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
        .qr-container{text-align:center;margin:40px 0;}
        .qr-code{width:240px;height:240px;margin:20px auto;border:8px solid rgba(255,255,255,0.3);border-radius:24px;padding:20px;background:#fff;box-shadow:0 25px 50px rgba(0,0,0,0.2);transition:all 0.3s ease;}
        .qr-code:hover{transform:scale(1.05) rotate(2deg);}
        table{width:100%;border-collapse:collapse;margin-top:25px;background:rgba(255,255,255,0.05);backdrop-filter:blur(20px);border-radius:16px;overflow:hidden;border:1px solid var(--glass-border);}
        th{padding:20px;background:rgba(255,255,255,0.15);color:#fff;font-weight:600;text-align:left;}
        td{padding:18px 20px;color:rgba(255,255,255,0.95);border-bottom:1px solid rgba(255,255,255,0.1);}
        tr:hover td{background:rgba(255,255,255,0.1);}
        .message{padding:20px 25px;border-radius:16px;margin:20px 0;font-weight:500;backdrop-filter:blur(15px);animation:slideInUp 0.5s ease;}
        .success{background:rgba(16,185,129,0.2);border:1px solid rgba(16,185,129,0.4);color:#10b981;}
        .error{background:rgba(239,68,68,0.2);border:1px solid rgba(239,68,68,0.4);color:#ef4444;}
        @keyframes slideInUp{from{opacity:0;transform:translateY(30px);}to{opacity:1;transform:translateY(0);}}
        @media(max-width:768px){.container{padding:15px;}.navbar{flex-direction:column;gap:20px;text-align:center;}.dashboard-grid{grid-template-columns:1fr;}}
    </style>
</head>
<body>
    <div class="particles" id="particles"></div>
    <div class="container">
        {% if session.user_id %}
        <div class="navbar">
            <div class="nav-brand"><i class="fas fa-qrcode"></i> QR Attendance Pro</div>
            <div class="nav-links">
                <a href="/dashboard"><i class="fas fa-tachometer-alt"></i> Dashboard</a>
                {% if session.role == 'student' %}<a href="/student"><i class="fas fa-user-graduate"></i> My QR</a>{% endif %}
                {% if session.role == 'admin' %}<a href="/admin"><i class="fas fa-crown"></i> Admin</a>{% endif %}
                <a href="/logout"><i class="fas fa-sign-out-alt"></i> Logout</a>
            </div>
        </div>
        {% endif %}
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="message {{ 'success' if category == 'success' else 'error' }}">
                        <i class="fas {% if category == 'success' %}fa-check-circle{% else %}fa-exclamation-triangle{% endif %}"></i> {{ message }}
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        {{ content|safe }}
    </div>
    <script>
        function createParticles(){const p=document.getElementById('particles');for(let i=0;i<80;i++){const particle=document.createElement('div');particle.className='particle';particle.style.width=particle.style.height=(2+Math.random()*4)+'px';particle.style.left=Math.random()*100+'%';particle.style.animationDuration=(15+Math.random()*15)+'s';particle.style.animationDelay=Math.random()*20+'s';p.appendChild(particle);}}createParticles();
        function scanQR(){const qr=prompt("📱 Scan QR Code (Enter full ID):");if(qr&&qr.length>10){fetch('/mark_attendance',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({qr_code:qr})}).then(r=>r.json()).then(d=>{if(d.success){alert('✅ '+d.message);location.reload();}else{alert('❌ '+d.message);}})}}
        function validateName(){
            let name = document.getElementById("fullname").value;
            let pattern = /^[A-Za-z]+ [A-Z]$/;
            if(!pattern.test(name)){
                document.getElementById("nameError").innerText =
                "Name must be like: Sanjitha C";
            }else{
                document.getElementById("nameError").innerText = "";
            }
        }
    </script>
</body>
</html>
'''

def make_qr_image(qr_data):
    qr = qrcode.QRCode(version=1, box_size=12, border=6)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#000", back_color="#fff")
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    return base64.b64encode(buffer.getvalue()).decode()

@app.route('/')
def index():
    if 'user_id' in session: return redirect('/dashboard')
    content = '''
    <div class="glass-card" style="max-width:600px;margin:0 auto;text-align:center;">
        <div style="font-size:100px;margin-bottom:30px;animation:pulse 2s infinite;">✨</div>
        <h1 style="color:#fff;font-size:48px;font-weight:900;margin-bottom:20px;background:linear-gradient(135deg,#fff,#e0e7ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">QR Attendance Pro</h1>
        <p style="color:rgba(255,255,255,0.9);font-size:22px;margin-bottom:40px;">Next-Gen Digital Attendance System • 2026</p>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:600px;margin:0 auto;">
            <a href="/login" class="btn"><i class="fas fa-sign-in-alt"></i> Login</a>
            <a href="/register" class="btn btn-secondary"><i class="fas fa-user-plus"></i> Register</a>
        </div>
        <div style="margin-top:40px;color:rgba(255,255,255,0.8);font-size:16px;">
            
        </div>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip().replace(".", "")
        username = request.form.get('username', '').strip()
        role = request.form.get('role', '').strip()
        password = request.form.get('password', '').strip()
        pattern = r'^[A-Za-z]+ [A-Za-z]$'
        if not re.match(pattern, name):
            flash("Name must be in format: 'Sanjitha C'", "error")
            return redirect('/register')
            role = request.form['role']
        pattern2 = r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{6,}$'

        # Password validation: letters + numbers + special char, min 8 chars
        password_pattern = r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'
        if not re.match(password_pattern, password):
            flash("Password must be strong: min 8 chars, include letters, numbers & special char", "error")
            return redirect('/register')
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return redirect('/register')
        qr_code = str(uuid.uuid4())
        user = User(username=username, password=password, name=name, role=role, qr_code=qr_code)
        db.session.add(user)
        db.session.commit()
        flash(f'✅ Welcome {name}! Please login.', 'success')
        return redirect('/login')
    
    content = '''
    <div class="glass-card" style="max-width:500px;margin:0 auto;">
        <h2 style="color:#fff;text-align:center;font-size:36px;margin-bottom:30px;"><i class="fas fa-user-plus"></i> Create Account</h2>
        <form method="POST">
            <div class="form-group"><label><i class="fas fa-user"></i> Full Name</label><input type="text" name="name" id="fullname" onkeyup="validateName()" required>
<small id="nameError" style="color:#ff6b6b;font-weight:600;"></small></div>
            <div class="form-group"><label><i class="fas fa-user-tag"></i> Username</label><input type="text" name="username" required></div>
            <div class="form-group"><label><i class="fas fa-users"></i> Role</label><select name="role"><option value="student">🎓 Student</option></select></div>
            <div class="form-group"><label><i class="fas fa-lock"></i> Password</label><input type="password" name="password" required></div>
            <button type="submit" class="btn"><i class="fas fa-rocket"></i> Launch Account</button>
        </form>
        <p style="text-align:center;margin-top:25px;color:rgba(255,255,255,0.8);">Already have account? <a href="/login" style="color:#fff;font-weight:600;">Sign In</a></p>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username, password=password).first()
        if user:
            session['user_id'] = user.id
            session['username'] = user.username
            session['name'] = user.name
            session['role'] = user.role
            flash(f'✅ Welcome back {user.name}!', 'success')
            return redirect('/dashboard')
        flash('❌ Invalid credentials!', 'error')
    
    content = '''
    <div class="glass-card" style="max-width:450px;margin:0 auto;">
        <h2 style="color:#fff;text-align:center;font-size:40px;margin-bottom:30px;"><i class="fas fa-sign-in-alt"></i> Welcome Back</h2>
        <form method="POST">
            <div class="form-group"><label><i class="fas fa-user"></i> Username</label><input type="text" name="username" required></div>
            <div class="form-group"><label><i class="fas fa-lock"></i> Password</label><input type="password" name="password" required></div>
            <button type="submit" class="btn"><i class="fas fa-arrow-right"></i> Enter System</button>
        </form>
        <p style="text-align:center;margin-top:25px;color:rgba(255,255,255,0.8);">New user? <a href="/register" style="color:#fff;font-weight:600;">Create Account</a></p>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session: return redirect('/login')
    user = User.query.get(session['user_id'])
    attendances = Attendance.query.filter_by(user_id=user.id).order_by(Attendance.date.desc()).limit(10).all()
    stats = len(attendances)
    table_rows = ''.join([f'<tr><td>{a.date}</td><td>{a.class_name}</td><td>{a.time.strftime("%H:%M")}</td></tr>' for a in attendances]) if attendances else '<tr><td colspan="3" style="text-align:center;color:#9ca3af;">No records yet</td></tr>'
    
    content = f'''
    <div class="glass-card">
        <h2 style="color:#fff;margin-bottom:25px;"><i class="fas fa-tachometer-alt"></i> Welcome {user.name}!</h2>
        <div class="dashboard-grid">
            <div class="stat-card"><div class="stat-number">{stats}</div><div>Total Classes</div></div>
            <div class="stat-card"><div class="stat-number">{user.qr_code[:12]}...</div><div>QR ID</div></div>
            <div class="stat-card"><div class="stat-number">{user.role.upper()}</div><div>Role</div></div>
        </div>
        <div style="text-align:center;margin:30px 0;"><button onclick="scanQR()" class="btn" style="max-width:350px;font-size:18px;"><i class="fas fa-camera"></i> 📱 Mark Attendance</button></div>
        <h3 style="color:#fff;margin:40px 0 20px 0;">📊 Recent Attendance</h3>
        <table><tr><th>Date</th><th>Class</th><th>Time</th></tr>{table_rows}</table>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/student')
def student():
    if 'user_id' not in session or session['role'] != 'student': return redirect('/login')
    user = User.query.get(session['user_id'])
    attendances = Attendance.query.filter_by(user_id=user.id).order_by(Attendance.date.desc()).limit(8).all()
    qr_img = make_qr_image(user.qr_code)
    today = date.today()

    total_students = User.query.filter_by(role="student").count()

    present_students = Attendance.query.filter_by(date=today).count()

    absent_students = total_students - present_students
    cards = f'''
    <div class="stat-card" style="padding:40px;">
       <div style="font-size:28px;font-weight:700;color:#22c55e;margin-bottom:10px;">
             ✅ Present : {present_students}
       </div>

       <div style="font-size:28px;font-weight:700;color:#ef4444;margin-bottom:10px;">
             ❌ Absent : {absent_students}
       </div>

       <div style="font-size:28px;font-weight:700;color:#facc15;">
             📊 Total : {total_students}
       </div>
    </div>
    '''
    
    content = f'''
    <div class="glass-card">
        <h2 style="color:#fff;text-align:center;font-size:32px;margin-bottom:30px;"><i class="fas fa-user-graduate"></i></h2>
        <div class="qr-container">
            <h3 style="color:#fff;margin-bottom:20px;">📱 Your Personal QR Code</h3>
            <img src="data:image/png;base64,{qr_img}" class="qr-code">
            <p style="color:#fff;font-size:20px;font-weight:600;margin:15px 0 10px 0;">{user.qr_code}</p>
            
        </div>
        <h3 style="color:#fff;margin-bottom:25px;">📈 Attendance History</h3>
        <div class="dashboard-grid">{cards}</div>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/admin')
def admin():
    if 'user_id' not in session or session['role'] != 'admin': return redirect('/login')
    users = User.query.filter(User.role != 'admin').all()
    attendances = Attendance.query.order_by(Attendance.time.desc()).limit(20).all()
    users_rows = ''.join([f'<tr><td>{u.id}</td><td>{u.name}</td><td><span style="color:#10b981">{u.role.title()}</span></td><td>{u.qr_code[:12]}...</td><td>{u.created_at.strftime("%Y-%m-%d")}</td></tr>' for u in users])
    att_rows = ''.join([f'<tr><td>{a.user_id}</td><td>{a.class_name}</td><td>{a.date}</td><td>{a.time.strftime("%H:%M")}</td></tr>' for a in attendances])
    
    content = f'''
    <div class="glass-card">
        <h2 style="color:#fff;margin-bottom:25px;"><i class="fas fa-crown"></i> Admin Control Panel</h2>
        <div class="dashboard-grid">
            <div class="stat-card"><div class="stat-number">{len(users)}</div><div>Total Users</div></div>
            <div class="stat-card"><div class="stat-number">{Attendance.query.count()}</div><div>Total Records</div></div>
        </div>
        <h3 style="color:#fff;margin:40px 0 20px 0;">👥 All Users</h3>
        <table><tr><th>ID</th><th>Name</th><th>Role</th><th>QR ID</th><th>Joined</th></tr>{users_rows}</table>
        <h3 style="color:#fff;margin:40px 0 20px 0;">📊 Recent Records</h3>
        <table><tr><th>User ID</th><th>Class</th><th>Date</th><th>Time</th></tr>{att_rows}</table>
    </div>
    '''
    return render_template_string(PRO_TEMPLATE, content=content)

@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    data = request.get_json()
    qr_code = data.get('qr_code')
    user = User.query.filter_by(qr_code=qr_code).first()
    if not user:
        return jsonify({'success': False, 'message': 'Invalid QR Code!'})
    if Attendance.query.filter_by(user_id=user.id, date=date.today()).first():
        return jsonify({'success': False, 'message': 'Already marked today!'})
    attendance = Attendance(user_id=user.id, class_name='Demo Class 2026')
    db.session.add(attendance)
    db.session.commit()
    return jsonify({'success': True, 'message': f'Attendance marked! 🎉'})

@app.route('/logout')
def logout():
    session.clear()
    flash('👋 See you soon!', 'success')
    return redirect('/')

if __name__ == '__main__':
    print("🌟" * 40)
    print("🎓 ULTIMATE QR ATTENDANCE PRO 2026 - LIVE!")
    print("🌐 http://localhost:5000")
    print("👑 Demo: admin / admin123")
    print("🌟" * 40)
    app.run(host='0.0.0.0', port=5000, debug=True)
