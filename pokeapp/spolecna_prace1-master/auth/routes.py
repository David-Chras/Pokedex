from flask import render_template, request, session, redirect, url_for
from . import auth_bp
from data_uzivatele import uzivatele
from .auth_service import AuthService

auth = AuthService(uzivatele)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    chyba = None

    if request.method == 'POST':
        email = request.form.get("email", "")
        password = request.form.get("password", "")

        uzivatel = auth.prihlasovani(email, password)

        if uzivatel is not None:
            session.clear()
            session["uzivatel_email"] = uzivatel.email
            session["uzivatel_jmeno"] = uzivatel.jmeno
            session["uzivatel_prijmeni"] = uzivatel.prijmeni
            session["uzivatel_role"] = uzivatel.role

            return redirect(url_for('home'))
        chyba = "Nesprávný e-mail nebo heslo"

    return render_template('login.html', chyba=chyba)

@auth_bp.route('/profile')
def profile():

    if session.get("uzivatel_email") is None:
        return redirect(url_for('auth.login'))
    return render_template('profile.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
