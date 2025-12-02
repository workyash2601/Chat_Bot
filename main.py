from google import genai
import speech_recognition as sr
import webbrowser
import pyttsx3
import pocketsphinx
import requests


recogniser=sr.Recognizer() #will recognissee what we speeak


def speak(text):
    engine=pyttsx3.init() # initalise pyttsx
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    speak(response.text)

client = genai.Client(api_key='AIzaSyCc16iPS67iElS9GbLLe5QoPJgIfd7fo10')



if __name__=="__main__":
    speak("initialising Echo..")
    while True:
        # obtain audio from the microphone
        recogniser = sr.Recognizer()

        
        # recognize speech using google
        print("recognising..")
        try:
            with sr.Microphone() as source:
                recogniser.adjust_for_ambient_noise(source, duration=1)
                print("listening..")
                audio = recogniser.listen(source, timeout=2)
                
            
            word= recogniser.recognize_google(audio)
            print(word)
            if (word.lower()=="echo"):
                speak("  Heeyy how can i help you ?")

                #listen for command
                with sr.Microphone() as source:
                    print("Say Something!")
                    audio = recogniser.listen(source)
                    command= recogniser.recognize_google(audio)

                    response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=command
                    )

                    print(response.text)
                    speak(response.text)
                    

                    
            

                    


        except Exception as e:
            print("Error; {0}".format(e))

print("Ok")
speak("Ok")

                    
                    





                    

                    



