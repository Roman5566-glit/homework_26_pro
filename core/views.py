from django.http import HttpRequest, HttpResponse

def hello_world_view(request: HttpRequest) -> HttpResponse:
    """
    Обробляє GET-запит до головної сторінки застосунку.

    Аргументи:
        request (HttpRequest): Об'єкт HTTP-запиту від Django.

    Повертає:
        HttpResponse: Об'єкт відповіді з HTML-текстом 'Hello World'.
    """
    html_content: str = """
    <!DOCTYPE html>
    <html lang="uk">
    <head>
        <meta charset="UTF-8">
        <title>Django Deploy</title>
        <style>
            body { font-family: Arial, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background-color: #f0f2f5; }
            .card { text-align: center; background: white; padding: 40px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
            h1 { color: #1a73e8; margin-bottom: 10px; }
            p { color: #5f6368; font-size: 1.1em; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🚀 Hello World!</h1>
            <p>Мій Django-застосунок успішно налаштований та готовий до деплою.</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_content)