# Smart Store

## Run on a Raspberry Pi

From the Raspberry Pi terminal:

```sh
git clone git@github.com:fairozaly/IoT-Project.git
cd IoT-Project
./setup.sh
cp .env.example .env
nano .env
source .venv/bin/activate
python src/app.py
```

Set `SECRET_KEY` and confirm the `RFID_PORT` value in `.env` before starting the application. The web interface is available at:

```text
http://<raspberry-pi-ip>:5000
```
