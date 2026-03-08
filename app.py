from flask import Flask, render_template, request
import os
from sketch import image_to_sketch

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "static"

@app.route("/", methods=["GET","POST"])
def index():

    sketch_image = None

    if request.method == "POST":

        file = request.files["image"]

        if file:

            input_path = os.path.join(UPLOAD_FOLDER,file.filename)
            file.save(input_path)

            output_path = os.path.join(OUTPUT_FOLDER,"sketch.png")

            image_to_sketch(input_path,output_path)

            sketch_image = output_path

    return render_template("index.html",sketch=sketch_image)

if __name__ == "__main__":
    app.run(debug=True)