from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

# JSON 데이터 로드
try:
    # 현재 파일 경로를 기준으로 data.json 경로 설정
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, 'data.json')
    
    with open(data_path, 'r', encoding='utf-8') as f:
        project_data = json.load(f)
except FileNotFoundError:
    project_data = {}
    print("Error: data.json 파일을 찾을 수 없습니다.")

# --- 웹 페이지 라우팅 (총 6개 페이지 구현 필수 [cite: 39]) ---

@app.route('/')
@app.route('/main') # 메인 페이지 [cite: 40]
def main_page():
    return render_template('main.html', data=project_data)

@app.route('/subject') # 작품주제 페이지 [cite: 40]
def subject_page():
    return render_template('subject.html', info=project_data.get('subject', {}))

@app.route('/rationale') # 실용적 근거 페이지 [cite: 40]
def rationale_page():
    return render_template('rationale.html', info=project_data.get('rationale', {}))

@app.route('/features') # 핵심기능 페이지 [cite: 40]
def features_page():
    return render_template('features.html', info=project_data.get('features', {}))

@app.route('/environment') # 구현환경 페이지 [cite: 40]
def environment_page():
    return render_template('environment.html', info=project_data.get('environment', {}))

@app.route('/team') # 팀 구성 및 역할 페이지 [cite: 40]
def team_page():
    return render_template('team.html', info=project_data.get('team', {}))

# --- API 라우팅 (API 호출은 /api/<페이지 명>으로 반환 [cite: 42]) ---

@app.route('/api/<page_name>')
def api_endpoint(page_name):
    page_key = page_name.lower()
    
    # JSON 데이터를 찾아서 반환
    if page_key in project_data:
        # Flask의 jsonify로 JSON 응답 반환
        return jsonify(project_data[page_key])
    else:
        # 해당 페이지의 데이터가 없을 경우 404 오류 반환
        return jsonify({"error": f"API for '{page_name}' not found"}, 404)

if __name__ == '__main__':
    # 로컬에서 실행 시 디버그 모드 사용
    app.run(host='0.0.0.0', port=5000, debug=True)