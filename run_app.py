import sys
import os

# 添加项目根目录和src目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(project_root, 'src')

sys.path.insert(0, project_root)
sys.path.insert(0, src_dir)

from src.main import create_app

app = create_app()
print('Starting server on http://127.0.0.1:5000')
app.run(debug=False, host='127.0.0.1', port=5000)