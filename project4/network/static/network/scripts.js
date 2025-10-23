
follow_button = document.getElementById("follow")

if (follow_button != null){
fetch(`/follow/${follow_button.dataset.username}`, {
    method: 'GET',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken') 
    },
})
.then(response => {
    if (!response.ok) {
        throw new Error(`HTTP error! Status: ${response.status}`);
    }
    response.json().then(data => {

    if ( data.following === true) {
            follow_button.innerHTML = "Unfollow"
        } else {
            follow_button.innerHTML = "Follow"
        }
})
})

follow_button.addEventListener("click", () => {
    fetch(`/follow/${follow_button.dataset.username}`, {
        method: 'POST', 
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken'),
        },
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        response.json().then(data => {
        
        followers = document.getElementById("followers")
        if ( data.following === true) {
                follow_button.innerHTML = "Unfollow"
                followers.innerHTML = Number(followers.innerHTML) + 1
            } else {
                follow_button.innerHTML = "Follow"
                followers.innerHTML = Number(followers.innerHTML) - 1
            }
    })
    })
})}

document.querySelectorAll('.like-button').forEach(button => {
    button.addEventListener('click', function() {
      const postId = button.dataset.postid;
      console.log(postId)
      fetch(`/like/${postId}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken') 
        },
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        response.json().then(data => {
            console.log(data.likes)
            button.innerHTML = " &#10084; " + data.likes
    })
    })
    });
  });


function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}



console.log("loaded js")