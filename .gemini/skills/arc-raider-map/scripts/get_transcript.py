import sys
import json
import re
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

def extract_video_id(url_or_id):
    # Regex for standard YouTube URLs
    regex = r'(?:https?://)?(?:www\.)?(?:youtube\.com/(?:[^/\n\s]+/\S+/|(?:v|e(?:mbed)?)/|\S*?[?&]v=)|youtu\.be/)([a-zA-Z0-9_-]{11})'
    match = re.search(regex, url_or_id)
    if match:
        return match.group(1)
    # Assume input is ID if no URL match and length is 11
    if len(url_or_id) == 11:
        return url_or_id
    return None

def fetch_transcript(video_id):
    try:
        # Instantiate API directly as per previous successful attempt
        api = YouTubeTranscriptApi()
        
        # Try to list transcripts to find best available language
        transcript_list = api.list(video_id)
        
        # Try to find English manually created, then English generated, then any English
        try:
            transcript = transcript_list.find_manually_created_transcript(['en'])
        except:
            try:
                transcript = transcript_list.find_generated_transcript(['en'])
            except:
                 # Fallback to the first available transcript (might be auto-generated in another language)
                 # But we prefer English translation if possible
                 try:
                    t = transcript_list.find_transcript(['en'])
                    transcript = t
                 except:
                    # If no English, take the first one and try to translate
                    first_transcript = next(iter(transcript_list))
                    if first_transcript.is_translatable:
                        transcript = first_transcript.translate('en')
                    else:
                        transcript = first_transcript

        # Fetch the actual data
        fetched_data = transcript.fetch()
        
        # Combine text
        # fetched_data is a list of FetchedTranscriptSnippet objects which behave like named tuples or have attributes
        # Based on previous output: FetchedTranscriptSnippet(text='...', ...)
        # We should check if it's a dict or object
        full_text = ""
        if fetched_data and isinstance(fetched_data[0], dict):
             full_text = " ".join([item['text'] for item in fetched_data])
        else:
             full_text = " ".join([item.text for item in fetched_data])
        
        return {
            "status": "success",
            "video_id": video_id,
            "transcript": full_text
        }

    except (TranscriptsDisabled, NoTranscriptFound):
        return {"status": "error", "message": "Transcripts are disabled or not found for this video."}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "error", "message": "Usage: python get_transcript.py <youtube_url_or_id>"}))
        sys.exit(1)

    input_arg = sys.argv[1]
    vid_id = extract_video_id(input_arg)
    
    if not vid_id:
        print(json.dumps({"status": "error", "message": "Invalid YouTube URL or ID." }))
        sys.exit(1)

    result = fetch_transcript(vid_id)
    print(json.dumps(result, indent=2))
