class Laadpaal:
    def __init__(self, id, location, status, power_output):
        self._id = id
        self._location = location
        self._status = status
        self._power_output = power_output
    
    # Getters
    def get_id(self):
        return self._id
    
    def get_location(self):
        return self._location
    
    def get_status(self):
        return self._status
    
    def get_power_output(self):
        return self._power_output
    
    # Setters
    def set_id(self, id):
        self._id = id
    
    def set_location(self, location):
        self._location = location
    
    def set_status(self, status):
        self._status = status
    
    def set_power_output(self, power_output):
        self._power_output = power_output