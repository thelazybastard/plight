# Plight

Plight allows you to document your mood at the end of the day, and generates plots and data based on it. 

## Download

- Download python on your system. This project was made, and tested, on version 3.15

- Download uv - a Python project manager

- Clone the git repository

- Enter the project directory and run using uv run. See usage

## Usage

Simply type the following in your terminal:

```console

uv run plight -a "happy"

```

or if you'd rather more verbosity:

```console

uv run plight --add "angry"

```

Run the program as it with the -h or --help flags to display a list of features

Note: The program only accepts the 8 common emotions based off Robert Plutchik's wheel of emotions, namely:
    
- joy,
- trust,
- fear,
- surprise,
- sadness,
- disgust,
- anger,
- anticipation,

## License

This project is licensed under the [MIT License](https://github.com/thelazybastard/plight/blob/master/LICENSE)

## Credits and Third Party License

[uv](https://github.com/astral-sh/uv/blob/main/LICENSE-MIT)

[Python](https://www.python.org/)

[Pillow] (https://github.com/python-pillow/Pillow/blob/main/LICENSE)

[tabulate] (https://github.com/astanin/python-tabulate/blob/master/LICENSE)