from flask import Flask, render_template, request, send_from_directory, redirect, url_for, session
import os
import sys
from datetime import timedelta

# Add Backend path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../Backend')))
from main import run_scraper

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # Needed for session
app.permanent_session_lifetime = timedelta(minutes=5)

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template("index.html")

@app.route('/scrape', methods=['POST'])
def scrape():
    url = request.form.get('url')
    if not url:
        return render_template("index.html", error="Please enter a URL.")

    try:
        output_path = run_scraper(url)
        folder_name = os.path.basename(output_path)

        # Store session flag to allow one-time access to result
        session['show_result'] = True
        session['result_folder'] = folder_name

        return redirect(url_for('result', folder=folder_name))
    except Exception as e:
        return render_template("index.html", error=str(e))

@app.route('/result/<folder>')
def result(folder):
    if not session.get('show_result') or session.get('result_folder') != folder:
        return redirect(url_for('index'))

    # Clear flag after first visit
    session.pop('show_result', None)

    base_output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../Backend/based_output'))
    folder_path = os.path.join(base_output_dir, folder)

    if not os.path.exists(folder_path):
        return render_template("index.html", error="Folder not found.")

    files = os.listdir(folder_path)
    return render_template("result.html", files=files, folder=folder)

@app.route('/download/<folder>/<filename>')
def download_file(folder, filename):
    base_output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../Backend/based_output'))
    folder_path = os.path.join(base_output_dir, folder)
    return send_from_directory(directory=folder_path, path=filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
