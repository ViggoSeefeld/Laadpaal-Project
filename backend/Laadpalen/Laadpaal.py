class Laadpaal:
    def __init__(self, serial: str = None, status: str = None, hardwareVersion: str = None, 
                 firmwareVersion: str = None, chassisTemperature: int = None, 
                 socketTemperature: int = None, isCharging: bool = None, isLocked: bool = None, 
                 autoStart: bool = None, remoteStart: bool = None, ledBrightness: int = None, 
                 ledColor: str = None, currentSessionId: str = None, phases: list = None, 
                 meter: dict = None, createdAt: str = None, updatedAt: str = None,
                 id: int = None, name: str = None, location: str = None, power_output: float = None):
        # Core identifiers
        self.id = id
        self.serial = serial
        self.name = name
        self.location = location
        
        # Status and power information
        self.status = status
        self.isCharging = isCharging
        self.isLocked = isLocked
        self.currentSessionId = currentSessionId
        self.power_output = power_output
        
        # Hardware information
        self.hardwareVersion = hardwareVersion
        self.firmwareVersion = firmwareVersion
        
        # Temperature data
        self.chassisTemperature = chassisTemperature
        self.socketTemperature = socketTemperature
        
        # LED settings
        self.ledBrightness = ledBrightness
        self.ledColor = ledColor
        
        # Operational settings
        self.autoStart = autoStart
        self.remoteStart = remoteStart
        
        # Phase and meter data
        self.phases = phases or []
        self.meter = meter or {}
        
        # Timestamps
        self.createdAt = createdAt
        self.updatedAt = updatedAt

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            serial=data.get('serial'),
            status=data.get('status'),
            hardwareVersion=data.get('hardwareVersion'),
            firmwareVersion=data.get('firmwareVersion'),
            chassisTemperature=data.get('chassisTemperature'),
            socketTemperature=data.get('socketTemperature'),
            isCharging=data.get('isCharging'),
            isLocked=data.get('isLocked'),
            autoStart=data.get('autoStart'),
            remoteStart=data.get('remoteStart'),
            ledBrightness=data.get('ledBrightness'),
            ledColor=data.get('ledColor'),
            currentSessionId=data.get('currentSessionId'),
            phases=data.get('phases'),
            meter=data.get('meter'),
            createdAt=data.get('createdAt'),
            updatedAt=data.get('updatedAt'),
            id=data.get('id'),
            name=data.get('name'),
            location=data.get('location')
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'serial': self.serial,
            'name': self.name,
            'location': self.location,
            'status': self.status,
            'isCharging': self.isCharging,
            'isLocked': self.isLocked,
            'currentSessionId': self.currentSessionId,
            'hardwareVersion': self.hardwareVersion,
            'firmwareVersion': self.firmwareVersion,
            'chassisTemperature': self.chassisTemperature,
            'socketTemperature': self.socketTemperature,
            'autoStart': self.autoStart,
            'remoteStart': self.remoteStart,
            'ledBrightness': self.ledBrightness,
            'ledColor': self.ledColor,
            'phases': self.phases,
            'meter': self.meter,
            'createdAt': self.createdAt,
            'updatedAt': self.updatedAt,
            'power_output': getattr(self, 'power_output', None)
        }
    
    # Getters (kept for backward compatibility)
    def get_id(self):
        return self.id
    
    def get_location(self):
        return self.location
    
    def get_status(self):
        return self.status
    
    def get_power_output(self):
        return self.power_output
    
    # Setters (kept for backward compatibility)
    def set_id(self, id):
        self.id = id
    
    def set_location(self, location):
        self.location = location
    
    def set_status(self, status):
        self.status = status
    
    def set_power_output(self, power_output):
        self.power_output = power_output