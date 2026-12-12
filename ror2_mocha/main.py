from pathlib import Path
from flask import Flask, render_template, abort, send_from_directory
from database_manager import list_items, get_item

app = Flask(__name__)

@app.route('/')
def home():
    items = list_items()
    return render_template('index.html', items=items)

@app.route('/item/<item>')
@app.route('/<item>')
def item_page(item):
    record = get_item(item)

    if record is None:
        abort(404)
    return render_template('item.html', item=record)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/serviceworker.js')
def serviceworker():
    response = send_from_directory(Path(app.static_folder) / 'js', 'serviceworker.js', mimetype='application/javascript')
    response.headers['Cache-Control'] = 'no-cache'
    return response

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
