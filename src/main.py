from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
import os
import sys

# 将项目根目录添加到Python路径中
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from api.fortune_api import fortune_bp
from api.compatibility_api import compatibility_bp
from api.hexagram_api import hexagram_bp

def create_app():
    app = Flask(__name__, 
                static_folder='../static',
                template_folder='../templates')
    CORS(app)
    
    # 注册蓝图
    app.register_blueprint(fortune_bp, url_prefix='/api/fortune')
    app.register_blueprint(compatibility_bp, url_prefix='/api/compatibility')
    app.register_blueprint(hexagram_bp, url_prefix='/api/hexagram')
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)