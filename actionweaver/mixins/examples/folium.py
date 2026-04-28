from typing import List

from pydantic import BaseModel

from actionweaver.actions.factories.function import action


class Place(BaseModel):
    lat: float
    lng: float
    description: str


class Folium:
    def verify_lib_installed(self):
        pass

    @action(name="ShowMap")
    def show_map(self, places: List[Place]) -> str:
        """
        Display a map with the provided latitude and longitude coordinates.

        This action requires proper integration with map services and may require API keys or authentication.
        Ensure that relevant documentation and dependencies are properly set up.

        This method requires `folium` installed
        """
        pass
