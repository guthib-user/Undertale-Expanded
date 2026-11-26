"""Resolve authored scene cues through directed, one-hop perception channels."""

CHANNELS = {"sight", "sound"}


def resolve_cues(event):
    """Return (observer, fact, subject) for the cues available at this moment.

    Each port says a particular cue can cross from one zone to another. Chained
    ports are intentionally not transitive. A bend or door can hide a speaker.
    """
    cast = event["cast"]
    ports = set()
    for source, destination, channel in event["ports"]:
        if channel not in CHANNELS:
            raise ValueError(f"Unknown perception channel {channel}")
        ports.add((source, destination, channel))

    observations = set()
    for cue in event["cues"]:
        channel = cue["channel"]
        if channel not in CHANNELS:
            raise ValueError(f"Unknown perception channel {channel}")
        origin = cast[cue["emitter"]]["zone"]
        for actor, observer in cast.items():
            if channel not in observer["channels"]:
                continue
            destination = observer["zone"]
            if origin != destination and (origin, destination, channel) not in ports:
                continue
            if set(cue.get("requires", [])) <= set(observer.get("skills", [])):
                observations.add((actor, cue["fact"], cue["subject"]))
    return sorted(observations)
