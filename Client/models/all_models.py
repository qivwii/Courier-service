from dataclasses import dataclass

@dataclass
class User:
    user_id: int
    fio: str
    role: str