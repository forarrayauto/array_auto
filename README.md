## Project Structure
```
root/
├── .devcontainer/
│   ├── devcontainer.json
│   └── Dockerfile
├── infrastructure/
│   ├── base/
│   │   └── abstract_test_base.py
│   └── utils/
│       ├── decorators.py
│       ├── assertions.py
│       ├── remote_http.py
│       ├── apv_helpers.py
│       ├── ssh_helpers.py
│       └── logger.py
├── tests/
│   ├── config/
│   │   └── settings.py
│   ├── slb/
│   │   └── test_slb_basic.py
│   ├── data/
│   └── conftest.py
├── logs/
├── run_test.sh
├── pytest.ini
├── .gitattributes
├── .gitignore
├── requirements.txt
└── README.md
```
## Prerequisites

1. Install Docker Desktop
https://www.docker.com/products/docker-desktop

2. Install Visual Studio Code
https://code.visualstudio.com/

3. Install VSCode extension Dev Containers

4. Install Git Bash (for Windows users)
https://gitforwindows.org/

5. Click on Hype-V service on Windows10/11

## Running Tests

To run all tests:
`./run_test.sh`

To run a specific test case by name:
`./run_test.sh test_case_name`