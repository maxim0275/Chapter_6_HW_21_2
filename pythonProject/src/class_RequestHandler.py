import os
from http.server import BaseHTTPRequestHandler
import requests
from dotenv import load_dotenv


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()


        load_dotenv()
        url = os.getenv("html_contacts")

        response = requests.get(url)
        if response.status_code == 200:
            html_content = response.text
            # Записать считанный html в файл
            with open('../html/html_contacts.html', "w", encoding="utf-8") as file_w:
                file_w.write(html_content)

            # Прочитать из файла только что записанный в него html ))) (ну не смешно??)
            with open('../html/html_contacts.html', "r", encoding="utf-8") as file_r:
                html_content_from_file = file_r.read()
            # Вывести содержимое в ответ
            # self.wfile.write(bytes(html_content, "utf-8"))
            self.wfile.write(bytes(html_content_from_file, "utf-8"))

