const socket = io();

socket.on('message', function(msg) {
    const chatbox = document.getElementById('chatbox');
    chatbox.innerHTML += '<p>' + msg + '</p>';
    chatbox.scrollTop = chatbox.scrollHeight;
});

function sendMessage() {
    const input = document.getElementById('msg');
    if(input.value.trim() !== "") {
        socket.send(input.value);
        input.value = '';
    }
}
