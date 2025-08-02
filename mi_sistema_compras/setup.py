from setuptools import setup, find_packages

setup(
    name='mi_sistema_compras',
    version='0.1.0',
    author='Tu Nombre',
    author_email='tu.email@example.com',
    description='Un sistema simple de gestión de clientes para una página de compras.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/tu_usuario/mi_sistema_compras', # Reemplaza con tu URL de GitHub si aplica
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
    entry_points={
        'console_scripts': [
            'mi_sistema_compras=mi_sistema_compras.app:menu',
        ],
    },
)