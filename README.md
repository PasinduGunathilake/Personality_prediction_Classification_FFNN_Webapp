# Personality Prediction ANN Webapp

A web application for predicting personality traits using an Artificial Neural Network (ANN). This project leverages machine learning techniques to analyze user input and predict personality types, providing an interactive and educational experience for users interested in psychology and AI.

## Features

- **User-Friendly Interface**: Simple web interface to input data and view results.
- **Machine Learning Model**: Built with an ANN to predict personality traits.
- **Educational**: Helps users understand how AI models can be used for psychological predictions.
- **Customizable**: Easily extendable for additional features or different datasets.

## Demo

_Screenshots or demo GIFs can be placed here._

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/PasinduGunathilake/Personality_prediction_ANN_Webapp.git
   cd Personality_prediction_ANN_Webapp
   ```

2. **Install dependencies:**  
   Ensure you have Python 3.x installed.

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```
   The webapp should now be running at `http://127.0.0.1:5000/` (or as indicated in the terminal).

## Usage

1. Open your web browser and navigate to the running app.
2. Enter the required input fields as prompted.
3. Submit the form to receive personality prediction results.

## Project Structure

```
Personality_prediction_ANN_Webapp/
├── app.py
├── requirements.txt
├── model/
│   └── ann_model.pkl
├── static/
│   └── (css, js, images)
├── templates/
│   └── index.html
└── README.md
```

- `app.py`: Main application file.
- `model/ann_model.pkl`: Pre-trained ANN model.
- `static/`: Static files for the web interface.
- `templates/`: HTML templates.

## Model

The ANN model is trained on a labeled dataset of personality traits. You can retrain or replace the model as needed by updating the `ann_model.pkl` file in the `model/` directory.

## Contributing

Contributions are welcome! Please open issues or pull requests to suggest features, improvements, or bug fixes.

## Acknowledgements

- Inspired by AI applications in psychology.
- Built with Python, Flask, and popular machine learning libraries.

## Contact

For questions or feedback, reach out via [GitHub Issues](https://github.com/PasinduGunathilake/Personality_prediction_ANN_Webapp/issues).
