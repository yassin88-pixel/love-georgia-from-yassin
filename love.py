from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>For Georgia 💌</title>
        <style>
            body {
                background: #171717;
                color: white;
                text-align: center;
                font-family: Arial;
                padding-top: 120px;
            }
            
            h1 {
                color: pink;
                font-size: 40px;
            }
            
            button {
                background: none;
                border: none;
                font-size: 100px;
                cursor: pointer;
            }
            
            #message {
                display: none;
                margin-top: 30px;
                animation: appear 2s;
            }
            
            @keyframes appear {
                from {opacity: 0;}
                to {opacity: 1;}
            }
        </style>
    </head>
    <body>
    
        <h2>Someone has a message for you...</h2>
        
        <button onclick="openLetter()">💌</button>
        
        <div id="message">
            <h1>I love you so much Georgia from Yassin 💖</h1>
            <p>You are special ✨</p>
        </div>
        
        <script>
            function openLetter() {
                document.getElementById("message").style.display = "block";
            }
        </script>
        
        </body>
        </html>
        """

app.run(host="127.0.0.1", port=5000)