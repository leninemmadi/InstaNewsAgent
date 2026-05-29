"""Instagram Graph API client.

Provides ``post_carousel(slides, caption, access_token)`` which posts a carousel
of up to 10 images (image URLs must be hosted publicly). For the placeholder
implementation we only illustrate the HTTP calls – actual media upload would
require creating media containers first.
"""

import os
import requests
from typing import List, Dict

GRAPH_API_BASE = "https://graph.facebook.com/v20.0"


def _get_user_id(access_token: str) -> str:
    """Retrieve the Instagram Business Account ID linked to the token.
    """
    # The token must belong to a Facebook Page that has an Instagram Business Account.
    resp = requests.get(
        f"{GRAPH_API_BASE}/me",
        params={"fields": "id", "access_token": access_token},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["id"]


def post_carousel(slides: List[Dict[str, str]], caption: str, access_token: str = None) -> None:
    """Post a carousel to Instagram.

    This is a **simplified** stub. A production implementation must:
    1. Upload each image URL (or binary) to create a media container.
    2. Collect the container IDs.
    3. Create the carousel container with those IDs.
    4. Publish it.
    The function below only demonstrates the final publish call.
    """
    if access_token is None:
        access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    if not access_token:
        raise ValueError("Instagram access token not provided")

    user_id = _get_user_id(access_token)
    # Build a minimal payload – real API requires image URLs and child_container_id array.
    payload = {
        "caption": caption,
        "access_token": access_token,
        # "media_type": "CAROUSEL",
        # "children": ",".join([slide.get("image_url", "") for slide in slides])
    }
    # Placeholder endpoint – in reality you would POST to /{ig-user-id}/media then /media_publish.
    endpoint = f"{GRAPH_API_BASE}/{user_id}/media"
    resp = requests.post(endpoint, data=payload, timeout=10)
    resp.raise_for_status()
    # In a real implementation you would handle the returned container ID and then call /media_publish.
    print("Carousel posted (stub). Response:", resp.json())
