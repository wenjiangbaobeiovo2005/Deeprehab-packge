#!/usr/bin/env python3
"""
Example of using deeprehab-angles package in a web application context.
"""

from flask import Flask, request, jsonify
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark


def create_app():
    """Create a Flask web application that uses deeprehab-angles."""
    app = Flask(__name__)
    
    @app.route('/')
    def index():
        """Serve a simple page with usage instructions."""
        return '''
        <h1>DeepRehab Angles Web API</h1>
        <p>This is a demonstration of using the deeprehab-angles package in a web application.</p>
        <p>To calculate joint angles, send a POST request to /calculate with JSON data containing landmark coordinates.</p>
        <p>Example JSON format:</p>
        <pre>
{
  "landmarks": [
    {"x": 0.0, "y": 0.0, "z": 0.0, "visibility": 1.0},
    // ... 33 landmarks in total
  ],
  "joints": ["knee_left", "knee_right", "shoulder_left", "shoulder_right"]
}
</pre>
        '''
    
    @app.route('/calculate', methods=['POST'])
    def calculate_angles():
        """Calculate joint angles based on provided landmarks."""
        try:
            data = request.get_json()
            
            if not data or 'landmarks' not in data:
                return jsonify({'error': 'Missing landmarks data'}), 400
            
            # Create Landmark objects from JSON data
            landmarks_data = data['landmarks']
            if len(landmarks_data) < 33:
                return jsonify({'error': 'Insufficient landmarks data (need 33)'}), 400
            
            landmarks = [
                Landmark(lm['x'], lm['y'], lm['z'], lm['visibility'])
                for lm in landmarks_data
            ]
            
            # Calculate requested angles
            results = {}
            joints = data.get('joints', [])
            
            for joint in joints:
                if joint == 'knee_left':
                    angle = knee_angle(landmarks, 'left')
                    results['knee_left'] = angle
                elif joint == 'knee_right':
                    angle = knee_angle(landmarks, 'right')
                    results['knee_right'] = angle
                elif joint == 'shoulder_left':
                    angle = shoulder_flexion_angle(landmarks, 'left')
                    results['shoulder_left'] = angle
                elif joint == 'shoulder_right':
                    angle = shoulder_flexion_angle(landmarks, 'right')
                    results['shoulder_right'] = angle
            
            return jsonify({
                'success': True,
                'angles': results
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return app


def main():
    """Run the web application."""
    print("🚀 Starting DeepRehab Angles Web API...")
    print("📂 Make sure you have Flask installed: pip install flask")
    print("🌐 Visit http://localhost:5000 to use the application")
    print("📝 Send POST requests to http://localhost:5000/calculate")
    
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)


# Example usage without running the web server
def example_usage():
    """Show example usage without running the web server."""
    print("DeepRehab Angles Package in Web Context")
    print("=" * 40)
    
    # Simulate landmarks data (as would be received from a client)
    landmarks_data = [
        {"x": 0.0, "y": 0.0, "z": 0.0, "visibility": 1.0}
        for _ in range(33)
    ]
    
    # Set up some example landmarks
    landmarks_data[23] = {"x": 0.0, "y": 2.0, "z": 0.0, "visibility": 1.0}  # Left hip
    landmarks_data[25] = {"x": 0.0, "y": 1.0, "z": 0.0, "visibility": 1.0}  # Left knee
    landmarks_data[27] = {"x": 1.0, "y": 1.0, "z": 0.0, "visibility": 1.0}  # Left ankle
    
    # Convert to Landmark objects
    landmarks = [
        Landmark(lm['x'], lm['y'], lm['z'], lm['visibility'])
        for lm in landmarks_data
    ]
    
    # Calculate angles
    left_knee = knee_angle(landmarks, 'left')
    print(f"Left knee angle: {left_knee:.1f}°")
    
    print("\nIn a web application, you would:")
    print("1. Receive landmark data from a client")
    print("2. Convert the data to Landmark objects")
    print("3. Use the deeprehab-angles functions to calculate angles")
    print("4. Return the results as JSON")


if __name__ == "__main__":
    # Run the example usage demonstration
    example_usage()
    
    print("\nTo run the actual web server, uncomment the following lines:")
    print("# app = create_app()")
    print("# app.run(debug=True)")