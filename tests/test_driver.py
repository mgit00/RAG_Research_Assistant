'''
tested
'''

from rag_scripts.pipeline.driver import Driver

def test_driver_file(): 
    driver = Driver().start()
    print('done')

    assert True 

test_driver_file()

# python -m tests.test_driver
