class Cashier:
    def __init__(self):
        self.total_idle_time = 0
        self.total_service_time = 0
        self.next_available_time = 0
    
    def serve_customer(self, customer):
        # Calculate idle time: if customer arrives after cashier is free
        if customer.arrival_time > self.next_available_time:
            idle_duration = customer.arrival_time - self.next_available_time
            self.total_idle_time += idle_duration
        
        # Update cashier state
        self.total_service_time += customer.service_time
        self.next_available_time = customer.service_end