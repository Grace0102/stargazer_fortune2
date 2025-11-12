import os
import sys

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import create_app

if __name__ == '__main__':
    app = create_app()
    print('Starting server on http://127.0.0.1:5002')
    app.run(debug=False, host='127.0.0.1', port=5002)