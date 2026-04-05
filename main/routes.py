from main import main_bp


@main_bp.route("/")
def hello_world():
    return "Hello World!"
