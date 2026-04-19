cei_template
------------


![alt text](https://badgen.net/badge/python/3.10/cyan?icon=pypi)


## Description

Project containing exercises from the Python course of the CEI school.

## Packaging

As this is a project developed for academic purposes, the packaging of the project will be done manually running this command in the terminal.
Remember to replace 'output_path' with the path where the artifact will be stored.

```
python setup.py bdist_wheel --dist-dir=/output_path
```

## Distribution

As this is a project developed for academic purposes, the distribution of the project will be done manually uploading the generated '.whl' file to the Colab working environment.
Inside the working directory '/content' in Colab, we will create a 'packages' directory where we will upload the generated artefacts.

## Usage

To install our package on the Colab notebook, we need to tell pip not to look for the package in PyPI or any other artifact repository, but to look for it in the path '/content/packages' in the Colab framework.

```
pip install cei_template --find-links=/content/packages
```

Once the package is installed, we can import it and start using it.

```
import cei_template
```

### Usage Example

```
```

## Credits

### Owner
- Your Name <your_mail@cei.es>
