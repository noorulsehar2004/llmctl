import os, time
from dotenv import load_dotenv
from llmctl.providers.gemini_provider import GeminiProvider
load_dotenv()
p = GeminiProvider(model='gemini-2.5-flash', api_key=os.environ['GEMINI_API_KEY'])
start = time.time()
for chunk in p.stream('Write a short story about a robot in a library'):
    print(f'[{time.time()-start:.2f}s]', chunk)