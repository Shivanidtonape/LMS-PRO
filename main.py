from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)

    print("✅ CREATE_APP CALLED")
    # 🔹 Import inside function (prevents circular & missing module crash)
    try:
        from routes.auth_routes import auth_bp
        app.register_blueprint(auth_bp, url_prefix="/auth")
        print("✅ auth_bp registered")
    except Exception as e:
        print("❌ auth_bp error:", e)

    try:
        from routes.followup_routes import followup_bp
        app.register_blueprint(followup_bp, url_prefix="/followups")
        print("✅ followup_bp registered")
    except Exception as e:
        print("❌ followup_bp error:", e)

    try:
        from routes.lead_routes import lead_bp
        app.register_blueprint(lead_bp, url_prefix="/leads")
        print("✅ lead_bp registered")
    except Exception as e:
        print("❌ lead_bp error:", e)

    try:
        from routes.employee_routes import employee_bp
        app.register_blueprint(employee_bp, url_prefix="/employees")
        print("✅ employee_bp registered")
    except Exception as e:
        print("❌ employee_bp error:", e)

    # 🔴 Quotation blueprint (separate debug)
    try:
        from routes.quotation_routes import quotation_bp
        app.register_blueprint(quotation_bp, url_prefix="/api/quotation")
        print("✅ quotation_bp registered")
    except Exception as e:
        print("❌ quotation_bp error:", e)

    # 🔹 Root Route
    @app.route("/")
    def home():
        return {"message": "LMS Backend Running 🚀"}

    # 🔹 Health Route
    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)