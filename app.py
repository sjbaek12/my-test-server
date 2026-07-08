from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>🚀 Render 파이썬 서버가 성공적으로 작동 중입니다!</h1>"

@app.route("/api/hello")
def hello_api():
    # 웹앱(프론트엔드)과 통신할 때 사용할 가짜 데이터 인터페이스
    return jsonify({
        "status": "success",
        "message": "안녕! 나는 렌더 클라우드에서 돌아가는 파이썬 서버야."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
