import librosa
import numpy as np 
import whisper
import warnings

# suppress messy warnings to print clear outcomes
warnings.filterwarnings("ignore")

def analyze_audio_peaks(video_path, top_n=3):
    '''
    Finds the loudest moments in the video 
    Returns a list of timestamps in seconds.

    '''

    print("Loading audio file....")
    #covert the video's audio into a numeric array(y).
    # sr = 16000 we are sampling the audio at 16,000 Heartz
    y,sr = librosa.load(video_path, sr=16000)

    #2 Audio Energy calculation  in small chunks.
    hop_length = 512
    rms = librosa.feature.rms(y=y, hop_length=hop_length)[0]

    # Convert the chunks back into actual time(seconds).
    frames = range(len(rms))
    times = librosa.frames_to_time(frames, sr=sr, hop_length=hop_length)

    #Sorting the volue array and grab the indices of the highest 'top_n' values.

    peak_indices = np.argsort(rms)[-top_n:]

     #map those indices back to our time array and sort them chronologically.

    peak_times = sorted([times[idx] for idx in peak_indices])

    print(f"Found top{top_n} loud moments at (seconds): {np.round(peak_times,1)}")
    return peak_times

def verify_with_whisper(video,path, timestamps, window_sec=10):
    '''
    Listens to the loud moments to verify if they are actual highlights.
    Returns a filtered list of timestamps.
    '''

    print("Loading Whisper AI model...")
    # we use 'tiny' because it runs fast on regular laptops.
    # for higher accuracy later, you can change this to 'base' or 'small'

    model = whisper.load_model("tiny")
    verified_highlights= []

    #Our target keywords
    keywords = ["goal","chance","save","what a","unbelievable","scores","shot","brilliant"]

    for t in timestamps:
         #calculate a  10-second window around the loud peak
         start_time = max(0, t - (window_sec/2))
         end_time = start_time + window_sec
         print(f" Transcribing audio from {round(start_time,1)}s to {round(end_time,1)}s...")

         try:
             # Tell Whisper to transcribe Only this specific 10-second slice 
             result = model.transcribe(video_path, clip_timestamps=f"{start_time}-{end_time}")
             text = result.get("text", "").lower()

             print(f" AI Heard: '{txt.strip()}'")

             if any(kw in text for kw in keywords):
                 print(" Keyword match! Highlight Confirmed.")
                 verified_highlights.append(t)

             else:
                 print(" No keywords found. Discarding peak.")

         except Exception as e:
             print(f" Error reading clip: {e}. Keeping peak just in case. ")
             verified_highlights.append(t)

    # if the AI couldn't find any keywords, we just return the original load peak as a backup.
    return verified_highlights if verified_highlights else timestamps

# - - - TEST BLOCK - - -
# This block only runs if you run this file directly, allowing us to test it !
if __name__ == "__main__":

    test_video = "test_match.mp4"

    import os
    if os.path.exists(test_video):
        print("Starting Audio Analysis Test...\n")
        loud_peaks = analyze_audio_peaks(test_video, top_n=3)
        final_peaks = verify_with_whisper(test_video, loud_peaks)
        print(f"\n Final highlight Timestamps: {np.round(final_peaks, 1)}")

    else:
        
        print(" To test, please add a short soccer video named 'test_match.mp4")







 
   
