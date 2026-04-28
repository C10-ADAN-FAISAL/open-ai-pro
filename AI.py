from flask import Flask, request, jsonify, render_template_string
import g4f

app = Flask(__name__)

# 🤖 AI ENGINE
def get_ai_response(query):
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[
                {
                    "role": "system",
                    "content": "You are Cyber AI Pro Max. Provide detailed, expert-level responses with code blocks if necessary."
                },
                {"role": "user", "content": query}
            ]
        )
        return response
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# 🌐 ULTRA PRO RESPONSIVE UI
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CYBER AI PRO | ADAN FAISAL</title>

    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;500;700&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/styles/tokyo-night-dark.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/highlight.min.js"></script>

    <style>
        :root {
            --primary: #00f2fe;
            --blue-glow: #0066ff;
            --danger: #ff4b2b;
            --bg-dark: #010204;
            --card-bg: rgba(15, 20, 30, 0.45);
        }

        * {
            box-sizing: border-box;
            -webkit-tap-highlight-color: transparent;
        }

        body {
            margin: 0;
            background: var(--bg-dark);
            font-family: 'Inter', sans-serif;
            color: #ffffff;
            height: 100vh;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            background-image:
                linear-gradient(rgba(0, 102, 255, 0.05) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 102, 255, 0.05) 1px, transparent 1px);
            background-size: 30px 30px;
        }

        .header {
            padding: 15px 20px;
            background: rgba(0, 0, 20, 0.95);
            border-bottom: 1px solid rgba(0, 102, 255, 0.4);
            display: flex;
            justify-content: space-between;
            align-items: center;
            z-index: 100;
            backdrop-filter: blur(15px);
        }

        .brand-box h1 {
            margin: 0;
            font-family: 'Orbitron', sans-serif;
            font-size: clamp(14px, 4vw, 18px);
            background: linear-gradient(90deg, #ffffff, #66b3ff, #00f2fe);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 2px;
        }

        /* 🔵 FIXED BLUE BANNER EFFECT */
        .pro-banner {
            font-family: 'Orbitron', sans-serif;
            font-size: clamp(10px, 3vw, 12px);
            font-weight: 900;
            letter-spacing: 2px;
            color: #ffffff;
            padding: 10px 18px;
            border-radius: 10px;
            border: 1px solid rgba(0, 102, 255, 0.8);
            background: linear-gradient(
                135deg,
                rgba(0, 80, 255, 0.25),
                rgba(0, 180, 255, 0.15)
            );
            box-shadow:
                0 0 10px rgba(0, 102, 255, 0.5),
                0 0 25px rgba(0, 102, 255, 0.35),
                inset 0 0 12px rgba(0, 180, 255, 0.2);
            text-transform: uppercase;
            animation: bluePulse 2s infinite ease-in-out;
        }

        @keyframes bluePulse {
            0% {
                box-shadow:
                    0 0 10px rgba(0, 102, 255, 0.4),
                    0 0 20px rgba(0, 102, 255, 0.2);
            }
            50% {
                box-shadow:
                    0 0 18px rgba(0, 140, 255, 0.8),
                    0 0 35px rgba(0, 140, 255, 0.5);
            }
            100% {
                box-shadow:
                    0 0 10px rgba(0, 102, 255, 0.4),
                    0 0 20px rgba(0, 102, 255, 0.2);
            }
        }

        .clear-btn {
            color: var(--danger);
            font-size: 9px;
            cursor: pointer;
            font-family: 'Orbitron';
            margin-top: 5px;
            text-shadow: 0 0 8px var(--danger);
            transition: 0.3s;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .clear-btn:hover {
            color: #fff;
            text-shadow: 0 0 15px var(--danger);
        }

        #chat-container {
            flex: 1;
            overflow-y: auto;
            padding: 25px 5%;
            display: flex;
            flex-direction: column;
            gap: 20px;
            scroll-behavior: smooth;
        }

        .msg {
            padding: 16px;
            border-radius: 12px;
            max-width: 88%;
            backdrop-filter: blur(15px);
            animation: fadeIn 0.4s ease-out;
            line-height: 1.6;
            font-size: 14.5px;
            border: 1px solid rgba(255,255,255,0.05);
            word-wrap: break-word;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(15px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .user {
            background: rgba(255, 255, 255, 0.08);
            align-self: flex-end;
            border-right: 3px solid #fff;
        }

        .ai {
            background: var(--card-bg);
            align-self: flex-start;
            border-left: 3px solid var(--blue-glow);
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        }

        .loader {
            display: none;
            align-self: flex-start;
            margin-left: 5%;
            margin-bottom: 20px;
        }

        .loading-text {
            color: var(--primary);
            font-family: 'Orbitron';
            font-size: 11px;
            letter-spacing: 2px;
        }

        .dots-container {
            display: inline-flex;
            gap: 4px;
            margin-left: 5px;
        }

        .dot {
            width: 5px;
            height: 5px;
            background: var(--primary);
            border-radius: 50%;
            animation: dotJump 1.4s infinite ease-in-out;
            box-shadow: 0 0 10px var(--primary);
        }

        .dot:nth-child(2) { animation-delay: 0.2s; }
        .dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes dotJump {
            0%, 80%, 100% {
                transform: scale(0.3);
                opacity: 0.2;
            }
            40% {
                transform: scale(1.2);
                opacity: 1;
            }
        }

        .footer {
            padding: 20px 5%;
            background: rgba(0,0,20,0.95);
            border-top: 1px solid rgba(0,102,255,0.2);
        }

        .input-wrapper {
            display: flex;
            gap: 12px;
            background: rgba(255,255,255,0.03);
            padding: 10px;
            border-radius: 12px;
            border: 1px solid rgba(0, 102, 255, 0.2);
        }

        textarea {
            flex: 1;
            background: transparent;
            border: none;
            color: #fff;
            outline: none;
            font-size: 16px;
            resize: none;
            max-height: 120px;
        }

        .send-btn {
            background: var(--primary);
            color: #000;
            border: none;
            padding: 10px 22px;
            border-radius: 8px;
            font-weight: 900;
            cursor: pointer;
            font-family: 'Orbitron';
            font-size: 11px;
            box-shadow: 0 0 15px var(--primary);
            transition: 0.3s;
        }

        .send-btn:hover {
            box-shadow: 0 0 30px var(--primary);
            background: #fff;
            transform: translateY(-2px);
        }

        pre {
            background: #000 !important;
            border: 1px solid #222;
            border-radius: 8px;
            padding: 10px;
            overflow-x: auto;
        }

        @media (max-width: 600px) {
            .footer { padding-bottom: 30px; }
            .msg { max-width: 95%; }
        }
    </style>
</head>
<body>

<header class="header">
    <div class="brand-box">
        <h1>CYBER CORE V4</h1>
        <div class="clear-btn" onclick="clearLogs()">[ CLEAR CHATS ]</div>
    </div>
    <div class="pro-banner">MADE BY ADAN FAISAL</div>
</header>

<main id="chat-container">
    <div class="msg ai">
        <span style="color: var(--primary); font-family: 'Orbitron'; font-size: 10px; letter-spacing: 1px;">[ STATUS: SECURE ]</span><br>
        Neural Core online. Powered by <b>Adan Faisal</b>. How may I assist you in this session?
    </div>
</main>

<div id="loader" class="loader">
    <span class="loading-text">⚡ AI</span>
    <div class="dots-container">
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
    </div>
</div>

<footer class="footer">
    <div class="input-wrapper">
        <textarea id="userInput" placeholder="Authorize query..." rows="1"></textarea>
        <button class="send-btn" onclick="processQuery()">SEND</button>
    </div>
    <p style="text-align: center; color: #444; font-size: 9px; margin-top: 12px; letter-spacing: 2px; font-family: 'Orbitron';">
        ADAN FAISAL SYSTEMS © 2026
    </p>
</footer>

<script>
    const chatBox = document.getElementById("chat-container");
    const loader = document.getElementById("loader");

    function updateChat(text, type) {
        const div = document.createElement("div");
        div.className = `msg ${type}`;
        div.innerHTML = type === "ai" ? marked.parse(text) : text;
        chatBox.appendChild(div);
        chatBox.scrollTop = chatBox.scrollHeight;

        document.querySelectorAll("pre code").forEach((el) => {
            hljs.highlightElement(el);
        });
    }

    function clearLogs() {
        chatBox.innerHTML = "";
        updateChat("<b>SYSTEM REPURPOSED.</b> All previous logs encrypted and wiped.", "ai");
    }

    async function processQuery() {
        const input = document.getElementById("userInput");
        const msg = input.value.trim();
        if (!msg) return;

        updateChat(msg, "user");
        input.value = "";
        input.style.height = "auto";

        loader.style.display = "block";
        chatBox.scrollTop = chatBox.scrollHeight;

        try {
            const res = await fetch("/chat", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message: msg })
            });

            const data = await res.json();
            loader.style.display = "none";
            updateChat(data.reply, "ai");
        } catch (e) {
            loader.style.display = "none";
            updateChat("⚠️ ENCRYPTION ERROR: Signal lost.", "ai");
        }
    }

    document.getElementById("userInput").addEventListener("input", function () {
        this.style.height = "auto";
        this.style.height = this.scrollHeight + "px";
    });

    document.getElementById("userInput").addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            processQuery();
        }
    });
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    reply = get_ai_response(data.get("message"))
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)