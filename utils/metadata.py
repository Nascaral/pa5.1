import json
from datetime import datetime
from typing import Any, Dict

class Metadata:
    def __init__(self):
        with open("/autograder/submission_metadata.json", "r") as f:
            self.__json: Dict[str, Any] = json.load(f)

    @property
    def id(self) -> int:
        return self.__json["id"]

    @property
    def due_date(self) -> datetime:
        return datetime.fromisoformat(self.__json["assignment"]["due_date"])
    
    @property
    def submission_time(self) -> datetime:
        return datetime.fromisoformat(self.__json["created_at"])
    
    @property
    def most_recent_submission(self) -> Any:
        submission_time = max([datetime.fromisoformat(s["submission_time"]) for s in self.__json["previous_submissions"]])
        return [s for s in self.__json["previous_submissions"] if datetime.fromisoformat(s["submission_time"]) == submission_time][0]

if __name__ == "__main__":
    metadata = Metadata()

    print(metadata.id)