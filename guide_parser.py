class GuideParser:
    def __init__(self, guide_data):
        self.guide_data = guide_data

    def get_zone_info(self, zone_name):
        zones = self.guide_data.get("zone_triggers", {})

        zone_info = zones.get(zone_name)

        if not zone_info:
            if zone_name.startswith("The "):
                zone_info = zones.get(zone_name[4:])
            else:
                zone_info = zones.get(f"The {zone_name}")

        if zone_info:
            print(f"Guide match found for: {zone_name}")
        else:
            print(f"No guide entry for: {zone_name}")

        return zone_info
    
        # 3. Case-insensitive fallback
        if not zone_info:
            lower_target = zone_name.lower()
            for key, val in zones.items():
                if key.lower() == lower_target:
                    zone_info = val
                    break

        if zone_info:
            print(f"Guide match found for: {zone_name}")
        else:
            print(f"No guide entry for: {zone_name}")

        return zone_info

    def get_zone_notes(self, zone_name):
        info = self.get_zone_info(zone_name)

        if not info:
            return [
                f"No guide data found for {zone_name}"
            ]

        return info.get(
            "hud_notes",
            []
        )

    def get_zone_tts(self, zone_name):
        info = self.get_zone_info(zone_name)

        if not info:
            return None

        return info.get("tts")

    def get_build_name(self):
        return self.guide_data.get(
            "build_name",
            "Unknown Build"
        )