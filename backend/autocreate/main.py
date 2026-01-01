# main.py
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["*"])

# --------------------------------------------------
# Register AutoCreate modules
# --------------------------------------------------

from autocreate.api.AutoCreate.audience_step import audience_bp
from autocreate.api.AutoCreate.budget_testing import budget_testing_bp
from autocreate.api.AutoCreate.campaign_goal import campaign_goal_bp
from autocreate.api.AutoCreate.copy_messaging import copy_messaging_bp
from autocreate.api.AutoCreate.creative_assets import creative_assets_bp

app.register_blueprint(audience_bp)
app.register_blueprint(budget_testing_bp)
app.register_blueprint(campaign_goal_bp)
app.register_blueprint(copy_messaging_bp)
app.register_blueprint(creative_assets_bp)

# --------------------------------------------------
# Root & Health
# --------------------------------------------------

@app.route("/")
def root():
    return {
        "service": "AutoCreate API",
        "modules": [
            "audience",
            "budget-testing",
            "campaign-goal",
            "copy-messaging",
            "creative-assets"
        ]
    }, 200


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "service": "autocreate"
    }, 200
