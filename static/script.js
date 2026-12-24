async function get_data(){
    const response = await fetch("/for-upd", {
        method: "GET",
    });

    const data = await response.json();

    return data.text;
}

const live_text = document.getElementById('live-text');
const last_updated = document.getElementById('last-updated')

async function update(){
    const data = await get_data();
    live_text.textContent = data;

    const now = new Date();
    const timeString = now.toLocaleTimeString();
    last_updated.textContent = "last updated: " + timeString
}

setInterval(update, 2000);