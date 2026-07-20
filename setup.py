
from setuptools import setup, find_packages

setup(
    name='eu_fair_pay_ml_model',
    version='0.1.0',
    description='EU Fair Pay ML Model template with fairness diagnostics and SHAP explainability',
    author='Your Name',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[
        'pandas>=2.0',
        'numpy>=1.24',
        'scikit-learn>=1.3',
        'pyyaml>=6.0',
        'joblib>=1.3',
        'shap>=0.44',
        'matplotlib>=3.7',
        'seaborn>=0.13',
    ],
)
