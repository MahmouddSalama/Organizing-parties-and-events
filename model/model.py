from database import *

def is_time_slot_available(date, start_time, end_time):
    events = fetch_events_on_date(date)
    for event in events:
        existing_start = datetime.strptime(event[0], "%H:%M")
        existing_end = datetime.strptime(event[1], "%H:%M")
        new_start = datetime.strptime(start_time, "%H:%M")
        new_end = datetime.strptime(end_time, "%H:%M")
        
        if not (new_end <= existing_start or new_start >= existing_end):
            return False 
    return True  


def get_best_event_time(event_date, event_duration):
    DEFAULT_START_TIME = "09:00"
    DEFAULT_END_TIME = "21:00"
    
    start_time = datetime.strptime(DEFAULT_START_TIME, "%H:%M")
    end_time = datetime.strptime(DEFAULT_END_TIME, "%H:%M")
    
    available_time = (end_time - start_time).seconds / 3600 
    
    if event_duration > available_time:
        raise ValueError("Event duration exceeds the default available time range.")
    
    best_start_time = start_time + timedelta(hours=(available_time - event_duration) / 2)
    best_end_time = best_start_time + timedelta(hours=event_duration)
    
    best_start_time_str = best_start_time.strftime("%H:%M")
    best_end_time_str = best_end_time.strftime("%H:%M")
    
    if is_time_slot_available(event_date, best_start_time_str, best_end_time_str):
        return best_start_time_str, best_end_time_str
    else:
        current_time = start_time
        while current_time + timedelta(hours=event_duration) <= end_time:
            proposed_start = current_time.strftime("%H:%M")
            proposed_end = (current_time + timedelta(hours=event_duration)).strftime("%H:%M")
            if is_time_slot_available(event_date, proposed_start, proposed_end):
                return proposed_start, proposed_end
            current_time += timedelta(minutes=30)  
        raise ValueError("No available time slot found for the event.")
    
    