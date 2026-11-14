from flask import render_template


def register_error_handlers(app):
    """Register custom HTTP error handlers."""

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404
