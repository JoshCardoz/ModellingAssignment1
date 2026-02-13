class Customer:
    def __init__(self, c_id, interarrival, arrival, service_duration):
        self.id = c_id
        self.interarrival_time = interarrival
        self.arrival_time = arrival
        self.service_time = service_duration
        
        self.service_start = 0
        self.service_end = 0
        self.waiting_time = 0
        self.time_in_system = 0
    
    def __repr__(self):
        return f"ID: {self.id} | Arr: {self.arrival_time} | Wait: {self.waiting_time} | End: {self.service_end}\n"
        