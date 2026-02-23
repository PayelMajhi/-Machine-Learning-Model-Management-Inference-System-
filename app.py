from flask import Flask, send_from_directory
from flask_cors import CORS
from controllers.upload_controller import upload_controller
from controllers.training_controller import training_controller
from controllers.inference_controller import inference_controller
from controllers.dashboard_controller import dashboard_controller
from controllers.controller import controller


def create_app():
    app = Flask(__name__)
    CORS(app)
    app.register_blueprint(controller)
    app.register_blueprint(upload_controller)
    app.register_blueprint(training_controller)
    app.register_blueprint(inference_controller)
    app.register_blueprint(dashboard_controller)

   
    
    return app



if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
