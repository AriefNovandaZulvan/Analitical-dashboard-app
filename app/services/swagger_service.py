from flask_swagger import swagger

def configure_swagger(app):
    """Configure Swagger with JWT security definitions"""
    swagger_obj = swagger(app)
    
    with app.app_context():
        swagger_obj['securityDefinitions'] = {
            'Bearer': {
                'type': 'apiKey',
                'in': 'header',
                'name': 'Authorization'
            }
        }
        swagger_obj['security'] = [{'Bearer': []}]
