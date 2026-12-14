"""Локальный сервер для демонстрационного сайта «Формула»."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 4173


class FormulaHandler(SimpleHTTPRequestHandler):
    """Раздаёт файлы сайта из папки проекта."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), FormulaHandler)
    print(f"Сайт «Формула» запущен: http://{HOST}:{PORT}")
    print("Чтобы остановить сервер, нажмите Ctrl+C.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
