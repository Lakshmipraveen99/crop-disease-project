from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    confidence = None
    image_path = None
    guidance = None
    error = None

    if request.method == "POST":

        if "leaf_image" not in request.files:
            error = "Please select a leaf image."

        else:
            file = request.files["leaf_image"]

            if file.filename == "":
                error = "Please select an image."

            else:
                filename = secure_filename(file.filename)
                filepath = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(filepath)

                image_path = "/" + filepath.replace("\\", "/")

                # DEMO ONLY — we will replace this with the
                # actual trained CNN model later.
                prediction = "Tomato - Early Blight"
                confidence = 92

                guidance = (
                    "Early identification can help with timely management. "
                    "For actual field treatment, consult an agricultural expert."
                )

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        image_path=image_path,
        guidance=guidance,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)