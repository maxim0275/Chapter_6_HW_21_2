from http.server import BaseHTTPRequestHandler


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        with open("../html/contacts_page.html", 'r', encoding="UTF-8") as file:
            html_content = file.read()
        # self.wfile.write(bytes(html_content, "utf-8"))
        self.wfile.write(html_content.encode('utf-8'))
