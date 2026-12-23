# My Life Calendar

[![CI](https://github.com/simonerigoni/my_life_calendar/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/simonerigoni/my_life_calendar/actions/workflows/ci.yml?query=branch%3Amain) [![License](https://img.shields.io/github/license/simonerigoni/my_life_calendar)](LICENSE.md) [![Python](https://img.shields.io/badge/python-3.15-blue)](pyproject.toml) [![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv) [![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit) [![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot)](https://renovatebot.com)

## Introduction

When I have first saw the [my life calendar]( https://www.ekn.io/calendar/) I was impressed by it. It made me think about how the time just flow without we noticing it. It is a great idea to visualize it so I have decided to make my own version of the life calendar.

## Software and Libraries

This project uses Python 3.15 and the most important packages are:

- [Django](https://www.djangoproject.com/)
- [Pandas](https://pandas.pydata.org/)
- [Numpy](https://numpy.org/)
- [openpyxl](https://openpyxl.readthedocs.io/en/stable/)

## Data

Have a look at the `data` folder and its [DATA.md](data/DATA.md) file.

## Local configuration

To set up a local environment and install all dependencies, run `uv sync` from the project folder.

Copy `.env.example` to `.env` and adjust the values if you need to:

```bash
cp .env.example .env
```

Settings are read in `my_life_calendar_project/config.py`. A project-root `.env` is required unless `ENV` is already set in the process environment (CI sets `ENV=github`). When `.env` is loaded, values already set in the process environment still take precedence. `DJANGO_SECRET_KEY` is always required: local development uses the dummy in `.env.example`, and CI passes a test-only dummy. There is no in-code fallback key.

For anything other than local use, set:

- `ENV` — environment name (default: `local`; does not change `DEBUG`)
- `DJANGO_DEBUG` — `true` or `false` (default: `true`)
- `DJANGO_SECRET_KEY` — required (see `.env.example` for a local dummy)
- `DJANGO_ALLOWED_HOSTS` — comma-separated hostnames (default: empty; fine for local `DEBUG`)

Then run the checks with:

```bash
uv run pre-commit run --all-files
uv run pytest
```

## Code Quality

Code quality is maintained through automated checks and linting using pre-commit.

Pre-commit is a framework for managing and maintaining multi-language pre-commit hooks. A pre-commit hook is a script that runs before a commit operation in a version control system. This allows to shift left code quality checks and remediations. You can change the hooks by updating the file `.pre-commit-config.yaml`.

To trigger the pre-commit hooks without an actual commit you can run `pre-commit run --all-files -v`.

It is also possible to run manually the individual tools:

- `uv run ruff check --fix`
- `uv run ruff format .`
- `uv run pyright .`

## Testing

Tests are implemented using `pytest` and coverage is tracked with `pytest-cov`. See [tests/TESTS.md](tests/TESTS.md) for how to run them and what each test file covers; the coverage report is in [tests/COVERAGE.md](tests/COVERAGE.md).

## Running the code

To run the application `uv run python manage.py runserver`. The default url to connect to it is http://127.0.0.1:8000/

## Results

The django application 

![Home](images/home.png)

In the home we can insert the birth date and the life expectancy. By pressing the Submit button we get a graph showing the day distribution and a table with all the days from the first day of the birth year classified as:

- light grey: days before the birth date and after the expected death date
- light pink: lived days before the current date
- light green: future days until the expected death date 

![Days](images/days.png)

By clicking the **Download** button is possible to download the calendar in Excel format

## List of activities

In the [TODO.md](TODO.md) file you can find the list of tasks and ongoing activities.

## Licensing and Acknowledgements

Have a look at [LICENSE.md](LICENSE.md) and thanks to [Erik K. Nyquist]( https://www.ekn.io/calendar/) for the ispiration.

## Outro

I hope this repository was interesting and thank you for taking the time to check it out. On my website you can find an [article](https://www.simonerigoni.net/) about it, on Medium a [story](https://medium.com/@simone-rigoni01/funny-little-python-project-my-life-calendar-aa1e751a69a0) and on my Blogspot you can find the same [post](https://simonerigoni01.blogspot.com/) in Italian. Let me know if you have any question and if you like the content that I create feel free to [buy me a coffee](https://www.buymeacoffee.com/simonerigoni).
