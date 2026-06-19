import requests
import time
import threading

img_urls = [
'https://images.unsplash.com/photo-1504208434309-cb69f4fe52b0', 
'https://images.unsplash.com/photo-1485833077593-4278bba3f11f', 
'https://images.unsplash.com/photo-1593179357196-ea11a2e7c119', 
'https://images.unsplash.com/photo-1526515579900-98518e7862cc', 
'https://images.unsplash.com/photo-1582376432754-b63cc6a9b8c3', 
'https://images.unsplash.com/photo-1567608198472-6796ad9466a2', 
'https://images.unsplash.com/photo-1487213802982-74d73802997c', 
'https://images.unsplash.com/photo-1552762578-220c07490ea1', 
'https://images.unsplash.com/photo-1569691105751-88df003de7a4', 
'https://images.unsplash.com/photo-1590691566903-692bf5ca7493', 
'https://images.unsplash.com/photo-1497206365907-f5e630693df0',
'https://images.unsplash.com/photo-1469765904976-5f3afbf59dfb'
]

# Part A: Download Fucntion no error handling

def download_image(url):
    filename = url.split('/')[-1] + '.jpg'
    response = requests.get(url, stream=True)
    with open(filename, 'wb') as fd:
        for chunk in response.iter_content(chunk_size=1024):
            fd.write(chunk)
    print(f"Downloaded: {filename}")

"""
# Part A: Download Function with no error handlings
 def download_image(url): 
    # Extract the filename first so it can be referenced in the exception block if needed
    filename = url.split('/')[-1] + '.jpg'
    
    try:
        # Added a timeout (10 seconds) so the thread doesn't hang forever if the server is slow
        response = requests.get(url, stream=True, timeout=10)
        
        # raise_for_status() throws an error if the HTTP request returns an unsuccessful status code (like 404 or 500)
        response.raise_for_status() 
        
        with open(filename, 'wb') as fd:
            for chunk in response.iter_content(chunk_size=1024):
                fd.write(chunk)
                
        print(f"Downloaded: {filename}")
        
    except requests.exceptions.RequestException as e:
        # This catches network issues: connection errors, timeouts, and bad HTTP statuses
        print(f"Network Error downloading {filename}: {e}")
        
    except OSError as e:
        # This catches file system issues (e.g., no disk space, permission denied)
        print(f"File System Error saving {filename}: {e}")
        
    except Exception as e:
        # A catch-all for any other unexpected crashes
        print(f"Unexpected Error with {filename}: {e}")
"""

# Part B: Sequential downloads

# 1. Start timer
t1 = time.perf_counter()

# 2. Call the function in Part A with arguments from the list sequentially
for url in img_urls:
    download_image(url)

# 3. End timer
t2 = time.perf_counter()

# 4. Print elapsed times
print(f"Elapsed time: {t2 - t1} seconds")

# Part C: Threaded downloads

start_time = time.perf_counter()

threads = []
for url in img_urls:
    thread = threading.Thread(target=download_image, args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

end_time = time.perf_counter()

print(f"Threaded elapsed time: {end_time - start_time} seconds")
