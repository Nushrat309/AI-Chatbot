const API = "http://localhost:8000/chat";

const chatBox = document.getElementById("chat-box");

function addMessage(text, type){

    const div = document.createElement("div");

    div.className = "message " + type;

    div.innerHTML = text;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;

}

async function sendMessage(){

    const input = document.getElementById("message");

    const message = input.value.trim();

    if(message=="") return;

    addMessage(message,"user");

    input.value="";

    try{

        const response = await fetch(API,{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                message:message
            })

        });

        const data = await response.json();

        // Change according to your API response
        addMessage(data.response || data.message || JSON.stringify(data),"bot");

    }

    catch(err){

        addMessage("Server Error","bot");

    }

}