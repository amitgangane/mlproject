from setuptools import setup, find_packages

def get_requirements(file_path: str) -> list[str]:
    '''This function will return the list of requirements'''
    reqyuirements = []
    with open(file_path) as file_obj:
        reqyuirements = file_obj.readlines()
        reqyuirements = [req.replace('\n', '') for req in reqyuirements]
        
        if '-e .' in reqyuirements:
            reqyuirements.remove('-e .')
    return reqyuirements


setup(
    name='MLproject',
    version='0.0.1',
    author='Amit',
    author_email='amitgangane00@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
    
   
    )