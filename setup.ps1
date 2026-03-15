python -m venv venv
.\venv\Scripts\activate
pip install django~=4.2.0 djangorestframework scikit-learn
django-admin startproject qr_billing_system .
python manage.py startapp accounts
python manage.py startapp products
python manage.py startapp cart
python manage.py startapp billing
python manage.py startapp recommendation
python manage.py startapp api
