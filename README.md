# LSTM Stock Price Prediction (Flask + Table UI)

A minimal Flask app that loads a pre-trained LSTM model (`stock.h5`) and predicts the next 7 days of stock closing prices for a given ticker (e.g., `AAPL`). Results are shown in a clean table UI.

---

## Features
- LSTM model (Keras) trained on historical Close prices
- Predicts next 7 calendar days from today
- Simple Flask backend (`/`)
- Attractive, responsive table-based UI (`templates/index.html`)
- Uses Yahoo Finance (`yfinance`) to fetch historical data for scaling context

---

## Project Structure
```
project/
├─ app.py
├─ stock.h5                # Your trained model (place here)
├─ requirements.txt
├─ .gitignore
├─ README.md
└─ templates/
   └─ index.html
```

> Keep `stock.h5` in the root next to `app.py`.

---

## Quickstart (Localhost)

1) Create & activate a virtual environment (recommended)
```bash
# Windows (PowerShell)
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Run the Flask app
```bash
python app.py
```
Open: http://127.0.0.1:5000

---

## Training (Optional)
If you need to (re)train the model, use your existing notebook/script that:
- downloads data via yfinance
- scales Close with MinMaxScaler
- builds a 2-layer LSTM and trains on sequences of length 60
- saves to `stock.h5`

Make sure the sequence length (60) matches what `app.py` expects.

---

## Configuration Notes

- Dates shown are calculated from today:
  ```python
  today = datetime.today().date()
  future_dates = [today + timedelta(days=i) for i in range(1, 8)]
  ```
- If you prefer trading days only, replace the above with a business-day calendar (e.g., using `pandas.bdate_range`) and map 7 next business days.

---

## Health Check
- If the page loads but no table appears, ensure:
  - `stock.h5` exists and is a valid Keras H5 model
  - your sequence length during training was 60
  - dependencies match requirements.txt (prefer a fresh venv)

---

## Push to GitHub — Step by Step

### 1) Initialize Git
```bash
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2) Add files & first commit
```bash
git add .
git commit -m "Initial commit: Flask LSTM stock predictor"
```

### 3) Create a new GitHub repo
- Go to GitHub → New repository
- Name it, keep it Public or Private
- Do not add a README or .gitignore (we already have them)

### 4) Connect local → remote
```bash
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

### 5) Subsequent updates
```bash
git add .
git commit -m "Update UI / fix date logic"
git push
```

---

## Common Pitfalls
- Do not commit your `venv/` (our `.gitignore` prevents this)
- If `tensorflow` is heavy, collaborators can install deps from `requirements.txt`
- If `stock.h5` is very large (>100MB), use Git LFS

---

## License
MIT (or choose your own).

---

## Credits
- Yahoo Finance data via yfinance
- Keras / TensorFlow for LSTM
- Flask for serving
