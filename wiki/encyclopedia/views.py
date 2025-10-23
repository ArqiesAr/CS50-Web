from django.shortcuts import render, redirect
import markdown2
from . import util
import random
import re

def index(request):
    
    try:
        queryrequest = request.GET['q']
    except:
        queryrequest = ''
    list_entries = []
    
    for entry in util.list_entries():
        if re.search(queryrequest, entry, flags=re.IGNORECASE):
            list_entries.append(entry)

    return render(request, "encyclopedia/index.html", {
        "entries": list_entries,
    })

def wikipage(request, TITLE):
    try:
        html = markdown2.markdown_path(f"entries/{TITLE}.md")
    except FileNotFoundError:
        html = "<h1> Error: This wiki page does not exist. </h1>"


    return render(request, 'encyclopedia/page.html', {
        "html": html,
        "title": TITLE
    }
    )

def randompage(request):
    rpage = random.choice(util.list_entries())

    return redirect('wikipage', TITLE=str(rpage))



# newpage
def newpage(request):
    error_insert = ''
    if request.POST:
        try:
            title = request.POST["t"]
            content = request.POST["minput"]
            is_valid = True
            for entry in util.list_entries():
                if title.lower() == entry.lower():
                    is_valid = False
            if is_valid:
                util.save_entry(title, content)
                return redirect('wikipage', TITLE=str(title))
            else:
                error_insert = '<div class="alert alert-primary alert1">Error, your submitted page already exists. </div>'
        except:
            print("Invalid query :3")

    return render(request, 'encyclopedia/newpage.html', {
        "errorinsert": error_insert 

    })


def editpage(request):
    title = request.GET['page']
    page_data = util.get_entry(title)

    if request.POST:
        page_data = request.POST["minput"]
        util.save_entry(title, page_data)
        return redirect('wikipage', TITLE=str(title))

    return render(request, 'encyclopedia/editpage.html', {
        "pagecontent": page_data
    })