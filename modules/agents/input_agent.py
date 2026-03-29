from modules.speech.speech_to_text import speech_to_text
from modules.vision.vision_parser import parse_timetable

def process_voice(audio_file):

    text = speech_to_text(audio_file)

    return text


def process_image(image):

    timetable = parse_timetable(image)

    return timetable


def process_text(text):

    return text