from youtube_transcript_api import YouTubeTranscriptApi
import os
from openai import OpenAI

video_id = 'k9WqpQp8VSU' # videoid, make it so i just need url

transcript = YouTubeTranscriptApi().fetch(video_id) # initial transcript from videoid

linked_transcript = ' '.join(snippet.text for snippet in transcript) # final combined transcript

# from deepseek

key = osgetenv('DEEPSEEK-API-KEY') # key

client = OpenAI(api_key=key,
base_url="https://api.deepseek.com")

# api call

response = client.chat.completions.create(
    model ="deepseek-chat",
    messages=[
        {"role": "user", "content": f"summarise this transcript\n\n{linked_transcript}"} # prompt, \n adds new line
    ],
    stream=False
)
print(response.choices[0].message.content)
