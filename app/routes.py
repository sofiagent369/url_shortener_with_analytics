# app/routes.py
from flask import Flask, request, render_template, redirect, url_for, flash
from .models import db, URL

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    try:
        original_url = request.form['original_url']
        new_url = URL(original=original_url)
        db.session.add(new_url)
        db.session.commit()
        flash(f'URL shortened to {new_url.short}', 'success')
        return redirect(url_for('index'))
    except Exception as e:
        app.logger.error(f"Error shortening URL: {e}")
        flash('Failed to shorten URL', 'danger')
        return redirect(url_for('index'))

@app.route('/<short>')
def redirect_to_url(short):
    try:
        url = URL.query.filter_by(short=short).first()
        if url is None:
            flash('URL not found', 'danger')
            return redirect(url_for('index'))
        url.visits += 1
        db.session.commit()
        return redirect(url.original)
    except Exception as e:
        app.logger.error(f"Error redirecting to URL: {e}")
        flash('Failed to access URL', 'danger')
        return redirect(url_for('index'))