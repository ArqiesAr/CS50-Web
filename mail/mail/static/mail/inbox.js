document.addEventListener('DOMContentLoaded', function() {

  // Use buttons to toggle between views
  document.querySelector('#inbox').addEventListener('click', () => load_mailbox('inbox'));
  document.querySelector('#sent').addEventListener('click', () => load_mailbox('sent'));
  document.querySelector('#archived').addEventListener('click', () => load_mailbox('archive'));
  document.querySelector('#compose').addEventListener('click',() => {compose_email(["", "", ""])});

  // By default, load the inbox
  load_mailbox('inbox');
});

function handleSubmit(event) {
  event.preventDefault()
  recipients = document.querySelector('#compose-recipients').value;
  subject = document.querySelector('#compose-subject').value;
  body = document.querySelector('#compose-body').value;
  console.log(recipients, subject, body);
  fetch('/emails', {
    method: 'POST',
    body: JSON.stringify({
        recipients: recipients,
        subject: subject,
        body: body
    })
  })
  .then(response => response.json())
  .then(result => {
      // Print result
      console.log(result);
      if (result["error"]){
        document.querySelector("#headerCompose").innerHTML = `<h1>${ result.error }</h1>`;
      } else {
        document.querySelector("#headerCompose").innerHTML = `<h1> Success sending your email! </h1>`;
      }
  });
  
}

function compose_email(values) {

  // Show compose view and hide other views
  document.querySelector('#emails-view').style.display = 'none';
  document.querySelector('#compose-view').style.display = 'block';
  document.querySelector('#email-view').style.display = 'none';

  // Clear out composition fields
  document.querySelector('#compose-recipients').value = values[0];
  document.querySelector('#compose-subject').value = values[1];
  document.querySelector('#compose-body').value = values[2];
  document.querySelector("#compose-form").addEventListener('submit', handleSubmit);
}

function showemail(emailid) {
  document.querySelector('#emails-view').style.display = 'none';
  document.querySelector('#email-view').style.display = 'block';
  document.querySelector('#compose-view').style.display = 'none';

  fetch('/emails/'+emailid, {
    method: 'PUT',
    body: JSON.stringify({
        read: true
    })
  })

  fetch('/emails/'+emailid)
    .then(response => response.json())
    .then(email => {
        // Print email
        console.log(email);

        document.querySelector('#email-view').innerHTML = `
        <div class="ev-header">
          <div class="ev-sender"> ${email.sender} </div>
          <div class="ev-timestamp"> ${email.timestamp} </div>
          <button id="archive" class="btn btn-danger"> Archive/Unarchive </button>
        </div>
        <div>Recipients: ${email.recipients}</div>
        <div class="emaillist"> ${email.body} </div>
        <button id="reply" class="btn btn-primary"> Reply </button>
        `;

        document.querySelector("#archive").addEventListener('click', () => {
        fetch('/emails/'+email.id, {
            method: 'PUT',
            body: JSON.stringify({
                archived: !email.archived
            })
          }) 
          load_mailbox('inbox');
          load_mailbox('inbox');
  
        })
        document.querySelector("#reply").addEventListener('click', () =>{
          if (email.subject.slice(0, 4) === "Re: "){
            compose_email([email.recipients, email.subject, `${email.timestamp} ${email.sender} wrote: ${email.body}`])
          } else {
            compose_email([email.sender, "Re: "+ email.subject, `${email.timestamp} ${email.sender} wrote: ${email.body}`])
          }
        })
    });
}

function load_mailbox(mailbox) {
  
  // Show the mailbox and hide other views
  document.querySelector('#emails-view').style.display = 'block';
  document.querySelector('#email-view').style.display = 'none';
  document.querySelector('#compose-view').style.display = 'none';

  // Show the mailbox name
  document.querySelector('#emails-view').innerHTML = `<h3>${mailbox.charAt(0).toUpperCase() + mailbox.slice(1)}</h3>`;
  fetch('/emails/'+ mailbox)
    .then(response => response.json())
    .then(emails => {
        // Print emails
        console.log(mailbox)
        console.log(emails);
        
        // ... do something else with emails ...
        emails.forEach(mail => {
          console.log(mail)
          inniehtml = `
          <div class="sender"> ${mail.sender} </div>
          <div class="subject"> ${mail.subject} </div>
          <div class="timestamp"> ${mail.timestamp} </div>
          `
          if (mail.read === false){
            const newEntry = document.createElement('div');
                newEntry.className = 'emaillist-unread emaillist';
                newEntry.value= mail.id;
                newEntry.innerHTML = inniehtml;
            document.querySelector('#emails-view').appendChild(newEntry);
            } 
          else {
            const newEntry = document.createElement('div');
              newEntry.className = 'emaillist-read emaillist';
              newEntry.innerHTML = inniehtml;
              newEntry.value= mail.id;
            document.querySelector('#emails-view').appendChild(newEntry);
            };
          })
        document.querySelectorAll('.emaillist').forEach(item => {
          item.addEventListener('click', () => {showemail(item.value)})
        })
    });
}