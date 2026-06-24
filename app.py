from flask import Flask, render_template, redirect, request, Response
from werkzeug.security import check_password_hash
from pathlib import Path
from dataclasses import dataclass, asdict
from datetime import datetime
from functools import wraps
import secrets
import time
import json
import os

@dataclass
class Post:
    id: int
    title: str
    description: str
    created_at: str

class PostManager():
    def __init__(self):
        self.json_path = Path("data/data.json")
        self.json_path.parent.mkdir(exist_ok=True)
        self.json_indent = 4

        if not self.json_path.is_file():
            with open(self.json_path, "w") as file:
                json.dump([], file, indent=self.json_indent)

    def get_posts(self):
        with open(self.json_path, "r") as file:
            posts = json.load(file)
        return [Post(**post) for post in posts]

    def get_post_by_id(self, post_id):
        post_list = self.get_posts()
        for post in post_list:
            if post.id == post_id:
                return post
        return None

    def write_posts(self, post_list):
        with open(self.json_path, "w") as file:
            json.dump(
                [asdict(post) for post in post_list],
                file,
                indent = self.json_indent
            )

    def get_time(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_post(self, title, description=""):
        post_list = self.get_posts()
        post_list.append(Post(
            id = max( (post.id for post in post_list), default=0 ) + 1,
            title = title,
            description = description,
            created_at = self.get_time()
        ))
        self.write_posts(post_list=post_list)

    def remove_post(self, post_id):
        post_list = self.get_posts()
        for post in post_list:
            if post.id == post_id:
                post_list.pop(post_list.index(post))
                self.write_posts(post_list)
                return 204
        return None

    def update_post(self, post_id, post_description):
        post_list = self.get_posts()
        for post in post_list:
            if post.id == post_id:
                post.description = post_description
                self.write_posts(post_list)
                return 203
        return None
        
app = Flask(__name__, template_folder="templates")
postman = PostManager()

##### admin side

ADMIN_USER = os.getenv("ADMIN_USER")
ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")

def check_admin():
    auth = request.authorization

    if not auth:
        return False

    user_valid = secrets.compare_digest(auth.username, ADMIN_USER)
    password_valid = check_password_hash(ADMIN_PASSWORD_HASH, auth.password)

    if not (user_valid and password_valid):
        time.sleep(1)
        return False

    return True
    
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not check_admin():
            return unauthorized()
        return f(*args, **kwargs)
    return wrapper

def unauthorized():
    return Response(
        "Authentication required",
        401,
        {
            "WWW-Authenticate":
            'Basic realm="Admin Area"'
        }
    )

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html")

@app.route("/admin")
@admin_required
def admin():
    post_list = postman.get_posts()
    return render_template("admin.html", posts = post_list)

@app.route("/delete/<int:post_id>", methods=['DELETE'])
@admin_required
def delete_post(post_id):
    status = postman.remove_post(post_id)
    return '', status

@app.route("/create", methods=['GET', 'POST'])
@admin_required
def create_post():
    if request.method == 'POST':
        data = request.form
        postman.add_post(
            data["title"],
            data["content"]
        )
        return admin()
    return render_template("create.html")

@app.route("/edit/<int:post_id>", methods=['GET', 'POST'])
@admin_required
def update_post(post_id):
    if request.method == 'POST':
        data = request.form
        postman.update_post(
            post_id,
            data["content"]
        )
        return admin()
    post = postman.get_post_by_id(post_id)
    if post == None:
        return render_template("404.html")
    return render_template("update.html", post=post)

### default user side
@app.route("/")
def root():
    post_list = postman.get_posts()
    return render_template("index.html", posts = post_list)

@app.route("/post/<int:post_id>")
def render_post(post_id):
    post = postman.get_post_by_id(post_id)
    if post == None:
        return render_template("404.html")
    return render_template("post.html", post = post)

if __name__ == "__main__":
    app.run(debug=True)