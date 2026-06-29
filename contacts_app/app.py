from flask import Flask, Response

app = Flask(__name__)


@app.route('/', methods=['GET'])
@app.route('/contacts', methods=['GET'])
def get_contacts():
    # Читаем содержимое HTML‑файла
    with open('contacts.html', 'r', encoding='utf-8') as file:
        html_content = file.read()

    # Возвращаем HTML с правильным Content-Type
    return Response(html_content, mimetype='text/html')


if __name__ == '__main__':
    app.run(debug=True, port=5000)
