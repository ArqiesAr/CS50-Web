function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
    return null;
}

function RefreshURList() {
    fetch('/linkslist')
    .then(response => response.json())
    .then(data => {
        const urllist = document.getElementById('urllist');
        urllist.innerHTML = ''; 
        console.log('Fetched URLs:', data);
        data.urls.forEach(urlObj => {
            const li = document.createElement('li');
            li.className= "url-item";
            li.innerHTML = `<div class=text> ${urlObj.name}: ${urlObj.link} </div>   <button class="btn btn-danger" style="margin-left: auto" value="${urlObj.name}">DELETE</button>`;
            urllist.appendChild(li);

        });
    })
    .catch(error => console.error('Error fetching URLs:', error));

}

function createurl() {
    const submit = document.getElementById('shorten');
    submit.onclick = () => {
        const url = document.getElementById('url').value;
        const name = document.getElementById('name').value;
        fetch('/createurl', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({ url: url, name: name })
        })
        .then(response => response.json())
        .then(data => {
            if (data.shortened_url) {
                alert(`Success: ${data.shortened_url}`);
            } else if (data.error) {
                alert(`Error: ${data.error}`);
            }
            RefreshURList();
        })
        .catch(error => console.error('Error:', error));
    };

}


function deleteurl() {
    const urllist = document.getElementById('urllist');
    if (!urllist) return;
    urllist.addEventListener('click', (event) => {
        const target = event.target;
        if (!target || !target.classList) return;
        if (!target.classList.contains('btn-danger')) return;

        const name = target.value;
        console.log('Deleting URL with name (delegated):', name);

        fetch('/deleteurl', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({ name: name })
        })
        .then(response => {
            const contentType = response.headers.get('content-type') || '';
            if (!response.ok) {
                // Try to parse JSON error if available
                if (contentType.includes('application/json')) return response.json().then(j => { throw j; });
                throw new Error(`Server returned ${response.status}`);
            }
            if (contentType.includes('application/json')) return response.json();
            throw new Error('Server did not return JSON.');
        })
        .then(data => {
            if (data.success) {
                alert(`Deleted: ${name}`);
                RefreshURList();
            } else if (data.error) {
                alert(`Error: ${data.error}`);
            } else {
                alert('Unexpected server response. See console for details.');
                console.log('Unexpected delete response:', data);
            }
        })
        .catch(error => {
            console.error('Error deleting URL:', error);
            const msg = (error && error.error) ? error.error : (error.message || String(error));
            alert(`Delete failed: ${msg}`);
        });
    });
}

document.addEventListener('DOMContentLoaded', () => {
    console.log('Document loaded');
    createurl();
    RefreshURList();
    deleteurl();
});