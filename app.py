# ------------------------------------------------
# IMPORT LIBRARIES
# ------------------------------------------------
from flask import Flask, render_template, request
import numpy as np
import os

from keras.preprocessing.image import load_img, img_to_array
from keras.models import load_model

# ------------------------------------------------
# LOAD MODEL
# ------------------------------------------------
model = load_model("cnn_model.h5")
print('@@ Model loaded successfully')


# ------------------------------------------------
# PREDICTION FUNCTION (WITH YOUR 22 MAPPINGS)
# ------------------------------------------------
def pred_plant_dieas(plant):

    # Load image with correct size
    test_image = load_img(plant, target_size=(128, 128))
    print("@@ Image Loaded for Prediction")

    # Normalize and reshape
    test_image = img_to_array(test_image) / 255.0
    test_image = np.expand_dims(test_image, axis=0)

    # Predict
    result = model.predict(test_image).round(3)
    print("@@ Raw result = ", result)

    pred = np.argmax(result)

    # ---------------------------------------
    # YOUR ORIGINAL MANUAL CLASS MAPPING
    # ---------------------------------------
    if pred == 0:
        return "Pepper bell Bacterial spot", 'Pepper__bell___Bacterial_spot.html'
    elif pred == 1:
        return 'Pepper bell healthy', 'Pepper__bell___healthy.html'
    elif pred == 2:
        return 'Potato Early blight', 'Potato___Early_blight.html'
    elif pred == 3:
        return 'Potato Late blight', 'Potato___Late_blight.html'
    elif pred == 4:
        return "Potato healthy", 'Potato___healthy.html'
    elif pred == 5:
        return "Tomato Bacterial spot", 'Tomato_Bacterial_spot.html'
    elif pred == 6:
        return "Tomato Early blight", 'Tomato_Early_blight.html'
    elif pred == 7:
        return "Tomato Late blight", 'Tomato_Late_blight.html'
    elif pred == 8:
        return "Tomato Leaf Mold", 'Tomato_Leaf_Mold.html'
    elif pred == 9:
        return "Tomato Septoria leaf spot", 'Tomato_Septoria_leaf_spot.html'
    elif pred == 10:
        return "Tomato Spider mites Two-spotted spider mite", 'Tomato_Spider_mites_Two_spotted_spider_mite.html'
    elif pred == 11:
        return "Tomato Target Spot", 'Tomato__Target_Spot.html'
    elif pred == 12:
        return "Tomato Yellow Leaf Curl Virus", 'Tomato__Tomato_YellowLeaf__Curl_Virus.html'
    elif pred == 13:
        return "Tomato mosaic virus", 'Tomato__Tomato_mosaic_virus.html'
    elif pred == 14:
        return "Tomato healthy", 'Tomato_healthy.html'
    elif pred == 15:
        return "Diseased cotton leaf", 'diseased_cotton_leaf.html'
    elif pred == 16:
        return "Diseased cotton plant", 'diseased_cotton_plant.html'
    elif pred == 17:
        return "Fresh cotton leaf", 'fresh_cotton_leaf.html'
    elif pred == 18:
        return "Fresh cotton plant", 'fresh_cotton_plant.html'
    elif pred == 19:
        return "Lettuce Bacterial", 'lettuceBacterial.html'
    elif pred == 20:
        return "Lettuce fungal", 'lettucefungal.html'
    elif pred == 21:
        return "Lettuce healthy", 'lettucehealthy.html'
    else:
        return "Unknown class detected", 'error.html'


# ------------------------------------------------
# FLASK APP
# ------------------------------------------------
app = Flask(__name__)


@app.route("/", methods=['GET'])
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/services")
def services():
    return render_template("services.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# ------------------------------------------------
# PREDICT ROUTE
# ------------------------------------------------
@app.route("/predict", methods=['POST'])
def predict():
    if 'image' not in request.files:
        return "No file uploaded"

    file = request.files['image']

    if file.filename == '':
        return "No image selected"

    filename = file.filename
    file_path = os.path.join("static/user_upload", filename)

    # Save file
    file.save(file_path)
    print("@@ Image saved:", file_path)

    # Predict
    pred_output, output_page = pred_plant_dieas(file_path)

    return render_template(output_page,
                           pred_output=pred_output,
                           user_image="user_upload/" + filename)


# ------------------------------------------------
# DASHBOARD CONFIGURATION
# ------------------------------------------------
import os

THINGSPEAK_CHANNEL_ID = os.getenv("THINGSPEAK_CHANNEL_ID", "2551875")
THINGSPEAK_READ_KEY = os.getenv("THINGSPEAK_READ_KEY")

DASHBOARD_FIELDS = [
    {"id": 1, "name": "Temperature"},
    {"id": 2, "name": "Humidity"},
    {"id": 3, "name": "Soil Density"},
    {"id": 4, "name": "Voltage"},
]

DEFAULT_RESULTS = 100
DEFAULT_UPDATE = 20

def thingspeak_chart_url(field_id, title=None):
    """Build ThingSpeak chart iframe URL"""
    base = f"https://thingspeak.com/channels/{THINGSPEAK_CHANNEL_ID}/charts/{field_id}"
    params = [
        f"results={DEFAULT_RESULTS}",
        "type=line",
        "dynamic=true",
        f"update={DEFAULT_UPDATE}",
    ]
    if title:
        params.append("title=" + title.replace(" ", "+"))
    if THINGSPEAK_READ_KEY:
        params.append(f"api_key={THINGSPEAK_READ_KEY}")
    return base + "?" + "&".join(params)


@app.route("/dashboard")
def dashboard():
    chart_urls = []
    for f in DASHBOARD_FIELDS:
        url = thingspeak_chart_url(f["id"], f["name"])
        chart_urls.append({"name": f["name"], "url": url})
    return render_template("dashboard.html", charts=chart_urls)


# ------------------------------------------------
# RUN APP
# ------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)
