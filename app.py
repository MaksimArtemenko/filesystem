import sqlite3
app = Flask(__name__)
app.secret_key = 'super-secret-key-for-pet-project'
app.config['DATABASE'] = 'app.db'
def get_db():
 if 'db' not in g:
 g.db = sqlite3.connect(app.config['DATABASE'])
 g.db.row_factory = sqlite3.Row
 return g.db
@app.teardown_appcontext
def close_db(error):
 db = g.pop('db', None)
 if db is not None:
 db.close()
def init_db():
 with app.app_context():
 db = get_db()
 with open('schema.sql', mode='r', encoding='utf-8') as f:
 db.commit()
init_db()
@app.route('/')
def index():
 return render_template('index.html')
 return render_template('register.html')
 return render_template('login.html')
import sqlite3
session
def get_db():
 g.db = sqlite3.connect(app.config['DATABASE'])
 return g.db
def close_db(error):
 db.close()
 with app.app_context():
 with open('schema.sql', mode='r', encoding='utf-8') as f:
 db.commit()
@app.route('/')
 return render_template('index.html')
@app.route('/register')
def register():
 return render_template('broken_page.html')
x
