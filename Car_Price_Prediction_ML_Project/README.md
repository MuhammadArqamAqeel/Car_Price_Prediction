1. Set Up Your Environment
Ensure you have Python installed, then open your terminal and install the required dependencies:
```bash
pip install streamlit scikit-learn pandas numpy

2. Note on Missing Binaries
 Important: The trained model binary (car_price_rf_model.pkl, ~298MB) and raw dataset (cardataset.csv) are omitted from this remote repository to comply with GitHub's file size limits.
To generate these components locally, run the ML_PROJECT.ipynb notebook sequentially from top to bottom. It will output the required .pkl file directly into your local directory.

3. Run the Application
Once the model file is sitting in your root directory, launch the UI by double-clicking Launch App.bat or manually running the following command:
streamlit run app.py

4.Technology Stack
UI Framework: Streamlit

Machine Learning: Scikit-Learn (Random Forest Regressor)

Data Processing: Pandas, NumPy

Automation: Windows Batch Scripting & VBScript
