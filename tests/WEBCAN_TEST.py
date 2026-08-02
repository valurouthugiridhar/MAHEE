from modules.webcam import WebcamModule

webcam = WebcamModule()

result = webcam.capture_photo()

print(result)