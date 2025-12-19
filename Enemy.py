class Enemy:
    enemy_type: str
    health_pts: int = 10
    attack_dmg: int = 2

    def talk(self) -> str:
        return f"I am a{self.enemy_type}. Be prarepared to fight!"
    
    def walk(self) -> str:
        return f"The {self.enemy_type} is walking towards you."     
    
    def attack(self) -> str:
        return f"The {self.enemy_type} attacks you for {self.attack_dmg} damage!"