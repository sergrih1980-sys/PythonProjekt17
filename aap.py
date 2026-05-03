from flask import Flask, request  # Исправлено: flask вместо flask

app = Flask(__name__)

def read_html_file(filename):
    """Читает HTML‑файл и возвращает его содержимое."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return None

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    """Обрабатывает все GET‑запросы и возвращает страницу «Контакты»."""
    html_content = read_html_file('contacts.html')
    if html_content:
        return html_content, 200, {'Content-Type': 'text/html; charset=utf-8'}
    else:
        error_404 = read_html_file('404.html')
        if error_404:
            return error_404, 404, {'Content-Type': 'text/html; charset=utf-8'}
        else:
            return '<h1>Ошибка 404: Файл contacts.html и 404.html не найдены!</h1>', 404, {'Content-Type': 'text/html'}

@app.route('/post-endpoint', methods=['POST'])
def handle_post():
    """Обрабатывает POST‑запросы: выводит данные в консоль."""
    data = request.get_data(as_text=True)
    print(f"Получен POST‑запрос. Данные:\n{data}")
    return 'Данные получены и выведены в консоль', 200

@app.errorhandler(404)
def not_found(error):
    """Кастомная страница для ошибки 404."""
    html_content = read_html_file('404.html')
    if html_content:
        return html_content, 404
    else:
        return '<h1>Страница не найдена (404)</h1>', 404

@app.errorhandler(500)
def internal_error(error):
    """Кастомная страница для ошибки 500."""
    html_content = read_html_file('500.html')
    if html_content:
        return html_content, 500
    else:
        return '<h1>Внутренняя ошибка сервера (500)</h1>', 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)