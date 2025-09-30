import speech_recognition as sr
import datetime
import pyttsx3


eng=pyttsx3.init()
eng.setProperty("rate",150)
eng.setProperty("volume",1)

def speak(text):
  print(f"ASSISTANT : {text}")
  eng.say(text)
  eng.runAndWait()

def process(query):
 query=query.lower()
 if "time" in query:
   time=datetime.datetime.now().strftime("%I:%M %p")
   return (f"The current time is {time}")

 elif "date" in query:
   date=datetime.datetime.now().strftime("%d/%m/%Y")
   return (f"The current date is {date}")
 else:
   return "Talk Like A Human"

recognizer = sr.Recognizer()
mic = sr.Microphone()
with mic as source:
  recognizer.adjust_for_ambient_noise(source)
  try:
    while True:
      print("Listening")
      audio=recognizer.listen(source)
      try:
        a=recognizer.recognize_google(audio)
        print("You said:",a)
        b=process(a)
        speak(b)
      except sr.UnknownValueError:
        print("COULD NOT UNDERSTAND AUDIO")
      except sr.RequestError as e:
        print("COULD NOT REQUEST RESULTS; {0}".format(e))
  except KeyboardInterrupt:
    print("Program Terminated by user")