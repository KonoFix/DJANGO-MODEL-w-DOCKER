from django.shortcuts import render
from django.http import HttpResponse
from datetime import date 

def index(request):
    # Today's date
    today = date.today()
    
    # Creating the HTML template with today's date
    template = f"""
    <html>
        <body>
            <h1>This is your first view</h1>
            <p>Data de hoje: <strong>{today}</strong></p>
        </body>
    </html>
    """
    
    return HttpResponse(content=template)

# Get_date view that returns today's date
def get_date(request):
    today = date.today()
    template = "<html>Today's date is {}</html>".format(today)
    return HttpResponse(content=template)
