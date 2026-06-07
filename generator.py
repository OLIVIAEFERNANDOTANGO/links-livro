import os

def generate_files():
    target_url = "https://www.youtube.com"
    html_content = """<!DOCTYPE html>
<html>
<head>
    <meta http-equiv=\"refresh\" content=\"0; url={url}\">
    <script>window.location.href = '{url}';</script>
</head>
<body>
    <p>Redirecionando para o vídeo...</p>
</body>
</html>"""

    # Generate 01.html to 63.html
    for i in range(1, 64):
        filename = f"{i:02d}.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html_content.format(url=target_url))

    # Generate index.html
    with open("index.html", "w", encoding="utf-8") as f:
        f.write("<!DOCTYPE html><html><body><h1>Lista de Links</h1><ul>")
        for i in range(1, 64):
            filename = f"{i:02d}.html"
            f.write(f"<li><a href='{filename}'>{filename}</a></li>")
        f.write("</ul></body></html>")

if __name__ == '__main__':
    generate_files()
    print('Arquivos gerados com sucesso.')