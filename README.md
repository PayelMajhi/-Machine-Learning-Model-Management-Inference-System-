A Machine Learning + Flask-based web application that predicts calories (energy_kcal) using nutritional inputs like protein, fat, carbohydrates, and fiber.

🚀 Features

Calorie prediction using ML
Multiple regression models:
Linear Regression
Ridge
Lasso
Elastic Net
Model comparison (R² score)
Automatic dashboard visualization
REST API-based prediction

🛠️ Tech Stack

Backend: Flask, Flask-CORS
ML: Scikit-learn, NumPy, Pandas
Visualization: Matplotlib, Seaborn

Model Storage: Joblib

📂 Project Structure
app.py
model_registry.py
dashboard_service.py
data_service.py
saved_models/
requirements.txt
⚙️ Installation
git clone https://github.com/your-username/calorie-prediction-system.git
cd calorie-prediction-system
pip install -r requirements.txt
python app.py

Server runs at:

http://localhost:5000
📊 Input & Output

Input:

Protein (g)
Fat (g)
Carbs (g)
Fiber (g)

Output:

Predicted Calories (kcal)

🔮 Future Scope

Cloud deployment
Frontend UI
Mobile app
Diet recommendation system
