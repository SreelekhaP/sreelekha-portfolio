from flask import Flask, render_template, send_from_directory, abort, request
import os

app = Flask(__name__, static_folder='static', template_folder='templates')

PROJECTS = [
    {
        "name": "🔒 LinkShield", 
        "desc": "Advanced URL threat detection", 
        "skills": ["ML Security", "FastAPI", "Transformers"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/LinkShield",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768148016/Linkshield_vnxih1.mp4"
    },
    {
        "name": "✨ Idealyze", 
        "desc": "AI content optimization", 
        "skills": ["NLP", "Transformers", "FastAPI"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/Idealyze",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768148082/Idealyze_beunxm.mp4"
    },
    {
        "name": "💬 Wiseverse", 
        "desc": "AI conversational chatbot", 
        "skills": ["LLMs", "Gradio", "PyTorch"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/Chatbot",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768148076/Wiseverse_urclv9.mp4"
    },
    {
        "name": "🎭 Avatarverse", 
        "desc": "Real-time AI avatar generation", 
        "skills": ["Computer Vision", "GANs", "WebGL"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/AvatarVerse",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768148034/Avatarverse_gaagdg.mp4"
    },
    {
        "name": "📄 GenDoc AI", 
        "desc": "Automated document generation", 
        "skills": ["LLMs", "PDF Generation", "Streamlit"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/GenDoc_AI",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768147961/GendocAI_mstcgi.mp4"
    },
    {
        "name": "🎵 DivineLoop", 
        "desc": "Audio-visual looping generator", 
        "skills": ["Audio Processing", "WebRTC", "FFmpeg"], 
        "live": "https://huggingface.co/spaces/sreelekhaputta2/DivineLoop",
        "video": "https://res.cloudinary.com/dtukrpjjc/video/upload/v1768147994/Divineloop_dmszyo.mp4"
    }
]

@app.route('/')
def index():
    return render_template('index.html', projects=PROJECTS, 
                         bg_video="https://res.cloudinary.com/dtukrpjjc/video/upload/v1768148773/bgg_gv8jxy.webm")

@app.route('/health')
def health():
    return {"status": "OK"}

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET,POST,OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    response.headers['Cache-Control'] = 'public, max-age=3600'
    return response

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
