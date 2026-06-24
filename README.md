# Personal Blog

A minimal personal blog built with Flask.

The project includes a public blog interface and a protected admin panel for creating, editing, and deleting posts.

The design uses a calm sage color palette with a clean modern layout.

## Features

* Public blog page
* Individual post pages
* Admin panel protected with authentication
* Create posts
* Edit posts
* Delete posts without page reload
* Custom 404 page
* Environment-based configuration
* Responsive layout

## Screenshots

Add screenshots here after deployment.

Example:

* Home page
* Admin page
* Create post page
* Mobile view

## Tech Stack

### Backend

* Python
* Flask
* Werkzeug

### Frontend

* HTML
* CSS
* JavaScript
* Jinja templates
* Font Awesome

## Project Structure

```text
personal-blog/
│
├── app.py
├── post_manager.py
├── requirements.txt
├── .env.example
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── admin.html
│   ├── create.html
│   ├── update.html
│   ├── post.html
│   └── 404.html
│
├── static/
│   ├── style.css
│   └── scripts.js
│
└── data/
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd personal-blog
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
ADMIN_USER=your_username
ADMIN_PASSWORD_HASH=generated_password_hash
```

Generate a password hash:

```python
from werkzeug.security import generate_password_hash

print(
    generate_password_hash(
        "your_password",
        method="scrypt"
    )
)
```

Copy the generated value into `.env`.

## Running the Project

Start the server:

```bash
python app.py
```

Open:

```text
http://localhost:5000
```

Admin page:

```text
http://localhost:5000/admin
```

## Future Improvements

* Markdown support
* Image upload support
* Search posts
* Categories and tags
* Draft posts
* Better admin dashboard
* Database integration
* Session-based authentication

## License

This project is available under the MIT License.
