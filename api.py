import re
from flask import Flask,request,jsonify
import joblib 
import numpy as np
import pandas as pd
from model  import *

app=Flask(__name__)

@app.route('/')
def home():
	return "Hello world"

@app.route('/add_events', methods=['POST'])
def add_event():
    data = request.form
    name = data.get('name')
    date = data.get('date')
    start_time = data.get('start_time')
    end_time = data.get('end_time')
    
    if not all([name, date, start_time, end_time]):
        return jsonify({"error": "Missing required fields"}), 400
    
    if not is_time_slot_available(date, start_time, end_time):
        return jsonify({"error": "Time slot is not available"}), 400
    
    event_tuple = (name, date, start_time, end_time)

    insert_event(name, date, start_time, end_time)
    
    return jsonify({"message": "Event added successfully", "event":{
                                                        "name": event_tuple[0],
                                                        "date": event_tuple[1],
                                                        "start_time": event_tuple[2],
                                                        "end_time": event_tuple[3]
                                                    }}), 201
    
    
@app.route('/events/best_time', methods=['GET'])
def get_best_time():
    event_date = request.form.get('date')
    event_duration = request.form.get('duration', type=float)
    
    if not event_date or not event_duration:
        return jsonify({"error": "Missing required parameters"}), 400
    
    try:
        start_time, end_time = get_best_event_time(event_date, event_duration)
        return jsonify({
            "date": event_date,
            "start_time": start_time,
            "end_time": end_time
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route('/events', methods=['GET'])
def list_events():
    date = request.form.get('date')
    if not date:
        return jsonify({"error": "Missing date parameter"}), 400
    
    events = fetch_events_on_date(date)
    print(events)
    event_list = [{
        "id": event[0],
        "name": event[1],
        "start_time": event[2],
        "end_time": event[3]
    } for event in events]
    
    return jsonify({"events": event_list}), 200

if __name__ == '__main__':
    app.run(debug=True)
