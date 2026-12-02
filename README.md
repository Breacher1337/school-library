# School Library
Capstone Project. created at 15/01/23


# How to install the project for use: (Especially if this is your first time)
  Make sure you have setup your Python Virtual Environment. This makes it so you have the version that is equivalent to the app we're using. To do this:
  
Go into the root directory of your project. And then type: 

```python
python -m venv .venv
```
This set ups the virtual environment. Next:

```python
.venv/Scripts/activate
```
This makes it so you're inside a virtual environment. 

Next, type in to your terminal:
```python
pip install -r requirements.txt
```

This installs any necessary requirements that is used by the project.
Note that you would have to `.venv/Scripts/activate` everytime you start VSCode, or any other IDE.

# Configuration (required)

The app reads all of its settings and secrets from environment variables, loaded from a `.env` file.
Copy the example file and fill it in:

```python
cp .env.example .env
```

At minimum, set `DJANGO_SECRET_KEY` — the app refuses to start without it. Generate one with:

```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

For local development you can also set `DJANGO_DEBUG=True` in your `.env`.
Never commit or share your `.env` file — it holds all your secrets.

Next, run:

```python
python manage.py collectstatic
python manage.py createsuperuser #You may input any superuser info you want
```
This collects the static files into `/static_root` for website use, and
creates a fresh superuser to login into the admin panel.

#Running the App:

In running the app, make sure to set `USE_POSTGRES=False` in your `.env` if you don't
have postgres installed, as the postgres settings are used for production and not locally.

Next, type this in your terminal:

```python
python manage.py runserver --insecure
```

This will run the app.




🚧 IN PROGRESS. 🚧

Contributors:
<a href="https://github.com/Breacher1337"> Breacher1337</a>
<img alt="breacher1337" src="https://avatars.githubusercontent.com/u/104563926?s=400&u=318f52cfbbca326b636a9da173c5fc553442ed37&v=4e" width="50" height="50">


