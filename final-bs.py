import whisper
from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip, ColorClip
import os

# Step 1: Extract audio from the video
def extract_audio_from_video(video_path, audio_path):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)

# Step 2: Transcribe the audio using Whisper AI
def transcribe_audio_with_whisper(audio_path):
    model = whisper.load_model("base")  # Choose your desired model size
    result = model.transcribe(audio_path)
    print(result)
    transcription = result['text']
    print(f"Transcription: {transcription}")
    return result

# Step 4: Apply captions to the video while preserving the original audio and video size
def add_captions_to_video_portrait(video_path, captions, output_video_path):
    video = VideoFileClip(video_path)
    
    # Define the portrait dimensions (e.g., 1080x1920 for Full HD)
    video_width = video.w
    video_height = video.h
    
    # # Resize the video to fit within the portrait dimensions
    # resized_video = video.resize(height=portrait_height)
    # resized_video = resized_video.on_color(
    #     size=(portrait_width, portrait_height),  # Ensure the canvas fits portrait
    #     color=(0, 0, 0),  # Black background
    #     col_opacity=1  # Fully opaque background
    # )
    
    text_clips = []
    
    # Create caption text clips
    for c in captions:
        caption = c['text']
        start_time = c['start']
        end_time = c['end']
        duration = end_time - start_time


        text_clip = TextClip(
            caption,
            fontsize=80,
            color="yellow",
            font="/Users/pushpa/Documents/VideoCaptionEnv/mine/fonts/SparkyStonesRegular-BW6ld.ttf",
            stroke_color="black",  # Border color (e.g., black)
            stroke_width=4, 
            size=(video_width - 100, None),  # Leave a margin on the sides
            method='caption',
        )
            
        text_clip = (text_clip
                     .set_pos(('center', video_height / 2 + 200))  # Position text at the bottom
                     .set_duration(duration)
                     .set_start(start_time))
        
        text_clips.append(text_clip)
    
    # Combine video and all text clips
    final_video = CompositeVideoClip([video] + text_clips, size=(video_width, video_height))
    
    # Write the final video with audio
    final_video.write_videofile(output_video_path, codec='libx264', audio_codec='aac', fps=video.fps)


# File paths
input_video = "#70.mov"
audio_file = "#70.mp3"
output_video = "#70-final.mp4"

# Step 1: Extract audio from the video
extract_audio_from_video(input_video, audio_file)

# Step 2: Transcribe the audio using Whisper AI
transcription = transcribe_audio_with_whisper(audio_file)

# Step 3: Generate captions every 3 seconds
video = VideoFileClip(input_video)
# captions = generate_captions_every_3_seconds(transcription, video.duration, interval=3)

# Step 4: Add captions to the video
add_captions_to_video_portrait(input_video, transcription['segments'], output_video)
