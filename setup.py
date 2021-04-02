# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open('requirements.txt') as f:
	install_requires = f.read().strip().split('\n')

# get version from __version__ variable in soft_dashboard/__init__.py
from soft_dashboard import __version__ as version

setup(
	name='soft_dashboard',
	version=version,
	description='Custom Dashboard using soft ui theme',
	author='Firsterp',
	author_email='support@firsterp.in',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
