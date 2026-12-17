
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Plant-specific symptom information
PLANT_DISEASES = {

    "Tomato": {
        "yellow_spots": {
            "name": "Possible Leaf Spot Disease",
            "details": "Yellow spots on tomato leaves may be associated with leaf spot diseases.",
            "care": "Remove badly affected leaves, avoid overhead watering and maintain good air circulation."
        },
        "brown_spots": {
            "name": "Possible Early Blight",
            "details": "Brown spots on tomato leaves may be associated with early blight.",
            "care": "Remove affected leaves, keep foliage dry and avoid watering directly on leaves."
        },
        "white_powder": {
            "name": "Possible Powdery Mildew",
            "details": "White powder-like patches may indicate powdery mildew.",
            "care": "Improve air circulation, remove severely affected leaves and avoid overcrowding."
        },
        "wilting": {
            "name": "Possible Water or Root Problem",
            "details": "Wilting may be caused by insufficient water, excess water or root problems.",
            "care": "Check soil moisture, ensure proper drainage and inspect the plant regularly."
        },
        "healthy": {
            "name": "Healthy Tomato Leaf",
            "details": "You selected that your tomato leaf looks healthy.",
            "care": "Continue regular watering, provide sufficient sunlight and monitor plant growth."
        }
    },

    "Potato": {
        "yellow_spots": {
            "name": "Possible Leaf Spot Problem",
            "details": "Yellow spots may be associated with leaf diseases or environmental stress.",
            "care": "Remove severely affected leaves and avoid excessive watering."
        },
        "brown_spots": {
            "name": "Possible Early Blight",
            "details": "Brown spots on potato leaves may be associated with early blight.",
            "care": "Remove affected foliage, avoid wetting leaves and maintain proper plant spacing."
        },
        "white_powder": {
            "name": "Possible Fungal Problem",
            "details": "White powder-like patches may indicate a fungal issue, but further inspection is needed.",
            "care": "Improve air circulation and seek local agricultural advice if symptoms spread."
        },
        "wilting": {
            "name": "Possible Water or Root Problem",
            "details": "Wilting may be related to water stress, root damage or disease.",
            "care": "Check soil moisture and drainage. Inspect the plant for spreading symptoms."
        },
        "healthy": {
            "name": "Healthy Potato Leaf",
            "details": "You selected that your potato leaf looks healthy.",
            "care": "Maintain balanced watering, suitable sunlight and regular plant monitoring."
        }
    },

    "Bell Pepper": {
        "yellow_spots": {
            "name": "Possible Bacterial Leaf Spot",
            "details": "Yellow spots may be associated with bacterial leaf spot or other leaf problems.",
            "care": "Remove affected leaves, avoid overhead watering and keep the plant area clean."
        },
        "brown_spots": {
            "name": "Possible Leaf Spot Disease",
            "details": "Brown spots may indicate a leaf spot problem or other environmental stress.",
            "care": "Remove badly affected leaves and maintain good air circulation."
        },
        "white_powder": {
            "name": "Possible Powdery Mildew",
            "details": "White powder-like patches may be associated with powdery mildew.",
            "care": "Improve air circulation and remove severely affected leaves."
        },
        "wilting": {
            "name": "Possible Water or Root Problem",
            "details": "Wilting may be caused by irregular watering, poor drainage or root problems.",
            "care": "Check soil moisture and ensure that excess water can drain away."
        },
        "healthy": {
            "name": "Healthy Bell Pepper Leaf",
            "details": "You selected that your bell pepper leaf looks healthy.",
            "care": "Continue regular watering and provide suitable sunlight."
        }
    }
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_image():

    if "plantImage" not in request.files:
        return jsonify({"message": "Please upload an image."}), 400

    file = request.files["plantImage"]

    plant = request.form.get("plantType", "")
    symptom = request.form.get("symptom", "")

    if plant not in PLANT_DISEASES:
        return jsonify({"message": "Please select a valid plant."}), 400

    if symptom not in PLANT_DISEASES[plant]:
        return jsonify({"message": "Please select a valid symptom."}), 400

    if file.filename == "":
        return jsonify({"message": "No image selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({"message": "Only JPG and PNG images are allowed."}), 400

    filename = secure_filename(file.filename)

    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    result = PLANT_DISEASES[plant][symptom]

    return jsonify({
        "message": "Plant assessment completed!",
        "plant": plant,
        "filename": filename,
        "diagnosis": result["name"],
        "details": result["details"],
        "care": result["care"]
    })


if __name__ == "__main__":
    app.run(debug=True)

