# Digital Closet & Outfit Planner

A personal wardrobe web app built with Django. Add the clothes you own, organize them into a digital closet, put pieces together into outfits, and keep track of what you wear.

## What you can do

- Create an account and sign in to your wardrobe.
- Add, edit, and remove clothing items, with photos and details such as category, color, brand, size, season, occasion, price, and purchase date.
- Browse clothing by category and mark favorite pieces.
- Build outfits from items in your closet and optionally add a mannequin image.
- Mark a saved outfit as worn; the app updates wear counts for its clothing items.
- View a dashboard and get outfit suggestions based on items in your wardrobe.

## Built with

- Python and Django
- MySQL
- HTML, CSS, JavaScript, and Django templates
- Pillow for image uploads

## Run locally

### Requirements

- Python 3
- MySQL Server
- A MySQL database named `digital_closet`

### Setup

Clone the repository and enter the project folder:

```bash
git clone https://github.com/hibasanana/digital-closet.git
cd digital-closet
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

Install the packages used by the project:

```bash
pip install django mysqlclient pillow
```

Create a MySQL database called `digital_closet`. Then update the `DATABASES` section in `digital_closet/settings.py` with your local MySQL username, password, host, and port. Keep real credentials out of Git commits.

Apply database migrations and start the development server:

```bash
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser. Register an account to start adding wardrobe items.

## Main pages

| Page | URL | Purpose |
| --- | --- | --- |
| Dashboard | `/` | Wardrobe overview |
| Digital closet | `/closet/` | Browse and manage clothing |
| Outfits | `/outfits/` | Create, edit, and wear saved outfits |
| Suggestions | `/suggestions/` | See outfit combinations from closet items |
| Register | `/register/` | Create an account |
| Login | `/login/` | Sign in |

## Project layout

```text
digital-closet/
├── closet/                 # Wardrobe and outfit app: models, views, templates, static files
├── digital_closet/         # Django project settings and URL configuration
├── manage.py
└── README.md
```

Clothing photos and mannequin images are uploaded under the local `media/` directory, which is excluded from Git.
