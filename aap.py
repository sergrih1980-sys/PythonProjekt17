from flask import Flask

app = Flask(__name__)

def read_html_file(filename):
    """Читает HTML‑файл и возвращает его содержимое."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return None
    except PermissionError:
        print(f"Ошибка: Нет доступа к файлу {filename}")
        return None
    except UnicodeDecodeError:
        print(f"Ошибка: Не удалось декодировать файл {filename} как UTF‑8")
        return None
    except Exception as e:
        print(f"Неожиданная ошибка при чтении файла {filename}: {e}")
        return None

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    """Обрабатывает все GET‑запросы и возвращает страницу «Контакты»."""
    html_content = read_html_file('contacts.html')
    if html_content:
        return html_content, 200, {'Content-Type': 'text/html; charset=utf-8'}
    else:
        # Если contacts.html не найден, пытаемся вернуть кастомную страницу 404
        error_404 = read_html_file('404.html')
        if error_404:
            return error_404, 404, {'Content-Type': 'text/html; charset=utf-8'}
        else:
            # Финальный fallback — простой текст
            return '<h1>Ошибка 404: Файл contacts.html и 404.html не найдены!</h1>', 404, {'Content-Type': 'text/html'}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)