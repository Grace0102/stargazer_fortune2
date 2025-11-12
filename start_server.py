import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.main import create_app

if __name__ == '__main__':
    app = create_app()
    print('Starting server on http://127.0.0.1:5000')
    app.run(debug=False, host='127.0.0.1', port=5001)