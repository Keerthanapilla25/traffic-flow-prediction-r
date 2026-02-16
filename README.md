# Traffic Flow Prediction App - Deployment Guide

## Quick Start (Local)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app:**
   ```bash
   streamlit run app.py
   ```

3. Open your browser to `http://localhost:8501`

## Deployment on Streamlit Cloud

### Prerequisites:
- Push all files to a GitHub repository
- Make sure these files are included:
  - `app.py`
  - `ml.ipynb`
  - `requirements.txt`
  - `traffic_model.pkl`
  - `scaler.pkl`
  - `TrafficTwoMonth.csv`
  - `.streamlit/config.toml` (configuration file)

### Steps:
1. Go to [streamlit.io](https://streamlit.io)
2. Click "Deploy" and select your GitHub repository
3. Select the branch and file (`app.py`)
4. Click "Deploy"

## Files Description

- **app.py** - Main Streamlit application
- **ml.ipynb** - Jupyter notebook with ML model training
- **traffic_model.pkl** - Trained Random Forest model (binary)
- **scaler.pkl** - StandardScaler for feature normalization
- **TrafficTwoMonth.csv** - Training dataset
- **requirements.txt** - Python dependencies
- **.streamlit/config.toml** - Streamlit configuration

## Important Notes

- The pickle files (`traffic_model.pkl` and `scaler.pkl`) must be in the same directory as `app.py`
- Ensure all files are committed to your Git repository
- Large files (like CSV) may need Git LFS for Streamlit Cloud hosting

## Troubleshooting

If you get "Error running app":
1. Check that `traffic_model.pkl` and `scaler.pkl` exist
2. Verify the file paths are correct
3. Check Streamlit logs for detailed error messages
4. Ensure all dependencies in `requirements.txt` are properly installed
