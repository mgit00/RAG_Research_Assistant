from RAG.app.config import config_settings, FilePaths

from dataclasses import asdict
import json 
'''
python -m tests.test_config 
'''

print ( json.dumps(config_settings.__dict__, indent= 4 )) 



