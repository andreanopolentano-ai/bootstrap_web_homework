from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs


class WebAppHandler(BaseHTTPRequestHandler):
    """Обработчик HTTP-запросов."""

    def do_GET(self) -> None:
        """Возвращает страницу контактов на любой GET-запрос."""
        self._send_html_file("contacts.html")

    def do_POST(self) -> None:
        """Принимает POST-запрос и печатает данные в консоль."""
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8")
        parsed_data = parse_qs(post_data)

        print("Получены данные формы:")
        for key, value in parsed_data.items():
            print(f"{key}: {value[0]}")

        self._send_html_file("contacts.html")

    def _send_html_file(self, file_name: str) -> None:
        """Читает HTML-файл и отправляет его клиенту."""
        try:
            with open(file_name, encoding="utf-8") as file:
                content = file.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))

        except FileNotFoundError:
            self.send_response(500)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("Файл страницы не найден".encode("utf-8"))


def run_server() -> None:
    """Запускает локальный сервер."""
    server_address = ("", 8000)
    httpd = HTTPServer(server_address, WebAppHandler)

    print("Сервер запущен: http://localhost:8000")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
