

video_links={
    "Trainer": "https://youtube.com/shorts/bMZAYciWobI?si=Skuqe8TEaA98QrEW",
    "Nurse " : "https://youtu.be/1RwrSEMei8g?si=IjFNH742Ys1GTYLK",
    "Teacher" : "https://youtube.com/shorts/IA5oYIlkoE0?si=YfBgQ8isXd7uqynb"

}


def get_video_links(mood):
    return video_links.get(mood)
