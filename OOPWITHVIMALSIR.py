# # x= "Aryan"
# #OPPS WITH VIMAL SIR

class VisitorForm:
    Name = input("Please enter your name: ")
    Email = input("Please enter your email: ")
    Phone = input("Please enter your phone number: ")
    Purpose = input("Please enter your purpose: ")

Aryan = VisitorForm()
print(Aryan.Name)
print(Aryan.Email)
print(Aryan.Phone)
print(Aryan.Purpose)

# import speech_recognition as sr
# import pyttsx3
# import os
# import datetime
# import wikipedia
# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[1].id)
#
#
# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()
#
#
# def wishme():
#
#     hour = int(datetime.datetime.now().hour)
#     if  0<=hour < 12:
#         speak("Good Morning!")
#     elif 12 <=hour < 18:
#          speak("Good Afternoon!")
#     else:
#         speak("Good Evening!")
#
#     speak("I am Jarvis, How may I help you?")
#
#
# def takecommand():
#
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         audio = r.listen(source)
#
#     try:
#         print("Recognizing...")
#         query = r.recognize_amazon(audio,)
#         print(f"User said: {query}\n")
#
#     except Exception:
#         print("Say that again please...")
#         return "None"
#     return query
#
#
# def jarvis_core():
#
#     wishme()
#     while True:
#
#         query = takecommand().lower()
#
#
#
#         # 1. Wikipedia Search
#         if 'wikipedia' in query:
#             speak('Searching Wikipedia...')
#             query = query.replace("wikipedia", "")
#             try:
#
#                 results = wikipedia.summary(query, sentences=2)
#                 speak("According to Wikipedia")
#                 print(results)
#                 speak(results)
#             except wikipedia.exceptions.PageError:
#                 speak(f"Sorry, I could not find anything about {query} on Wikipedia.")
#
#
#         elif 'open notepad' in query:
#
#             npath = "C:\\Windows\\system32\\notepad.exe"
#
#             os.startfile(npath)
#             speak("Opening Notepad for you.")
#
#         elif 'the time' in query:
#             strtime = datetime.datetime.now().strftime("%H:%M:%S")
#             speak(f"Sir, the time is {strtime}")
#
#         elif 'how are you' in query:
#             speak("I am functioning optimally, thank you for asking.")
#
#         elif 'exit' in query or 'stop' in query:
#             speak("Goodbye! Have a nice day.")
#             break
#
#         elif query != "none":
#             speak(f"I did not recognize the command '{query}'. Please try again.")
#
# if __name__ == "__main__":
#     jarvis_core()







