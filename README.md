# Hydroponic Plant Disease Detection

A Flask web app that identifies plant diseases from a leaf photo using a convolutional neural network (CNN). Upload an image and the app returns the predicted disease class.

## Features

- Image upload and prediction through the `/predict` route (images resized to 128 x 128)
- Pages for home, about, services and contact, plus a dashboard that embeds ThingSpeak charts (live sensor data)
- Pre-trained Keras model included (`cnn_model.h5`)

## Project structure

| Path | Purpose |
|------|---------|
| `app.py` | Flask application: routes, model loading, prediction. |
| `cnn_model.h5` | Trained CNN model. |
| `Model/` | Model files from training. |
| `templates/` | HTML pages. |
| `static/` | CSS, images and chart assets. |
| `Images/` | Screenshots of the app. |
| `Various Plant Disesse Detection Prediction DataSet/` | Image dataset used to train the model (large, about 7,000 files). |

## Run locally

```bash
git clone https://github.com/anish0045h/hydroponic.git
cd hydroponic
pip install flask numpy tensorflow keras pillow
flask --app app run
```

Then open http://127.0.0.1:5000 in your browser. Uploaded images are saved to `static/user_upload/`.

## Notes

- The dataset folder makes this repository large (hundreds of MB). If you only need the app, you do not need the dataset to run it.
- Related projects: [plant_health-](https://github.com/anish0045h/plant_health-) and [tomato_disease](https://github.com/anish0045h/tomato_disease).
