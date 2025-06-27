# OS Vector Style Custom



## Configuration - Get and set your Ordnance Survey API Project key

1. Copy `api/templates/config.sample.js` to `api/templates/config.js`
2. Edit `config.js` and replace `YOUR_API_KEY_HERE` with your actual OS Data Hub API project key - more instrucitons in the config.sample.js file.

### how to get the API key:
GO to osdatahub.os.uk
Register and set up an API project
Include both OS Vector Tiles API  **AND** NGD Tiles API. Grab the key from the resulting project and put it into the app/templates/config.js file you set up above.

## Setup Python Virtual Environment

1. Create virtual environment:
    ```bash
    python3 -m venv venv
    ```

2. Activate virtual environment:
    - On macOS/Linux (bash/zsh):
        ```bash
        source venv/bin/activate
        ```
    - On Windows (Command Prompt):
        ```cmd
        venv\Scripts\activate.bat
        ```
    - On Windows (PowerShell):
        ```powershell
        venv\Scripts\Activate.ps1
        ```

3. set environemtn variables and run it:
    ```bash
    export PYTHONPATH=.
    export FLASK_APP=api/app.py
    flask run
    ```

To deactivate the virtual environment when you're done, simply run:
```bash
deactivate
```

this is all set up to be published to Vercel if you have an account... simply:

```bash
vercel
```