from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title
    
    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# GET all events (helper endpoint for testing)
@app.route("/events", methods=["GET"])
def get_events():
    """Get all events."""
    return jsonify([event.to_dict() for event in events]), 200


# GET single event (helper endpoint for testing)
@app.route("/events/<int:event_id>", methods=["GET"])
def get_event(event_id):
    """Get a specific event by ID."""
    for event in events:
        if event.id == event_id:
            return jsonify(event.to_dict()), 200
    return jsonify({"error": "Event not found"}), 404


# CREATE - Add a new event
@app.route("/events", methods=["POST"])
def create_event():
    """
    Create a new event from JSON input.
    
    Expected JSON body:
        {"title": "Event Name"}
    
    Returns:
        201 Created with new event data
        400 Bad Request if title is missing
    """
    # Task 2: Get JSON data from request
    data = request.get_json()
    
    # Validate input - ensure title is provided
    if not data or 'title' not in data or not data['title']:
        return jsonify({"error": "Title is required"}), 400
    
    # Task 3: Generate new ID and create event
    # Find the highest current ID and add 1
    new_id = max([event.id for event in events]) + 1 if events else 1
    
    # Create new Event object
    new_event = Event(new_id, data['title'])
    
    # Add to in-memory database
    events.append(new_event)
    
    # Task 4: Return the created event with 201 status
    return jsonify(new_event.to_dict()), 201


# UPDATE - Modify an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    """
    Update the title of an existing event.
    
    Args:
        event_id: Integer event ID from URL path
    
    Expected JSON body:
        {"title": "Updated Event Name"}
    
    Returns:
        200 OK with updated event data
        404 Not Found if event doesn't exist
        400 Bad Request if title is missing
    """
    # Task 2: Get JSON data from request
    data = request.get_json()
    
    # Validate input
    if not data or 'title' not in data or not data['title']:
        return jsonify({"error": "Title is required"}), 400
    
    # Task 3: Find the event and update it
    for event in events:
        if event.id == event_id:
            # Update the title
            event.title = data['title']
            
            # Task 4: Return updated event
            return jsonify(event.to_dict()), 200
    
    # Event not found
    return jsonify({"error": "Event not found"}), 404


# DELETE - Remove an event
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    """
    Remove an event from the list.
    
    Args:
        event_id: Integer event ID from URL path
    
    Returns:
        204 No Content if successfully deleted
        404 Not Found if event doesn't exist
    """
    # Task 3: Find and remove the event
    for i, event in enumerate(events):
        if event.id == event_id:
            # Remove event from list
            events.pop(i)
            
            # Task 4: Return 204 No Content (successful deletion, no body)
            return '', 204
    
    # Event not found
    return jsonify({"error": "Event not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)