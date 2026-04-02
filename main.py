import sounddevice as sd
import scipy.io.wavfile as wav
import sys
import speech_recognition as sr
from googletrans import Translator

poziom = ""
translator = Translator()
recognizer = sr.Recognizer()
pkt = 0
bad = 0
duration = 5  # sekundy nagrania
sample_rate = 44100
words_by_level = {
    "łatwy": ["kot", "pies", "jabłko", "mleko", "słońce"],
    "średni": ["banan", "szkoła", "przyjaciel", "okno", "żółty"],
    "trudny": ["technologia", "uniwersytet", "informacja", "wymowa", "wyobraźnia"]
}
poziom = input("Wybierz poziom trudności: łatwy, średni, trudny  ")
if poziom != "łatwy" and poziom != "średni" and poziom != "trudny":
    sys.exit("To nie jest poziom trudności !")


word_list = words_by_level[poziom]
for i in word_list:
    print("Przetłumacz na język angielski: ", i)
    print("Mów teraz...")
    recording = sd.rec(
      int(duration * sample_rate), # liczba próbek do nagrania
      samplerate=sample_rate,      # częstotliwość próbek
      channels=1,                  # 1 znaczy mono nagranie
      dtype="int16")               # typ danych dla nagranych próbek
    sd.wait()  # czekanie na zakończenie nagrywania

    wav.write("output.wav", sample_rate, recording)


    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        odp = recognizer.recognize_google(audio, language="en-EN")
        print("Powiedziałeś:", odp)

        translation = translator.translate(i,dest="en", src = "pl").text # 'en' w argumencie oznacza język angielski
        print(translation)
        if odp == translation:
            pkt += 1
            print("Dobrze! Dostajesz punkt. Masz",pkt,"punktów.")
        else:
            bad += 1
            print("Żle! Poprawne tłumaczenie to ", translation,", masz ",pkt,"punktów. Możesz popełnić jeszcze ",3 - bad,"błędów.")
        if bad == 3:
            sys.exit("Popełniłeś 3 błędy! Przegrywasz!")
        print("----------------------------------------------------------------------------------------------------------------------------------------------------")

    except sr.UnknownValueError:# - jeśli Google nie mogło zrozumieć mowy z powodu hałasu lub ciszy
        bad += 1
        print("Mowa nie została rozpoznana. Poprawne tłumaczenie to ", translation,", masz ",pkt,"punktów. Możesz popełnić jeszcze ",3 - bad,"błędów.")
    except sr.RequestError as e:             # - jeśli nie ma połączenia z Internetem lub API jest niedostępne
        print(f"Błąd usługi: {e}")
        sys.exit()
print("Brawo! Umiesz wszystkie słowa z poziomu", poziom," !!!")