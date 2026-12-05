# # Storing data in variables
# x = 10
# y = 5
# name = "Alice"

# # Basic arithmetic
# total = x + y

# # Printing variables (using an 'f-string' to mix text and variables)
# print(f"Hi {name}, the total of {x} + {y} is {total}.")


# # input() always captures text as a String
# user_name = input("What is your name? ")
# print(f"Great to meet you, {user_name}!")

# # To get a number, you must convert it using int() or float()
# age_input = input("How old are you? ")
# age = int(age_input)  # Converts the text to an integer (whole number)
# print(f"Next year, you will be {age + 1} years old.")




# score = 85

# if score >= 90:
#     print("Grade: A")
# elif score >= 80:
#     print("Grade: B")
# else:
#     print("Grade: C or below")

#     # Defining a function with 'def'
# def greet_user(username):
#     print(f"Hello, {username}! Have a fantastic day.")

# # Calling the function
# greet_user("Bob")
# greet_user("Charlie")


# # This is a comment. Python ignores lines starting with '#'
# print("Hello, World!")
# print("Welcome to Python programming!")

# import random

# secret_number = random.randint(1, 10)
# print("I'm thinking of a number between 1 and 10.")

# guess = int(input("Take a guess: "))

# if guess == secret_number:
#     print("Correct! You win!")
# else:
#     print(f"Wrong! The number was {secret_number}.")


# import random

# choices = ["rock", "paper", "scissors"]

# print("--- Rock, Paper, Scissors ---")
# user_choice = input("Enter rock, paper, or scissors: ").lower()
# computer_choice = random.choice(choices)

# print(f"Computer chose: {computer_choice}")

# if user_choice == computer_choice:
#     print("It's a tie!")
# elif (user_choice == "rock" and computer_choice == "scissors") or \
#      (user_choice == "paper" and computer_choice == "rock") or \
#      (user_choice == "scissors" and computer_choice == "paper"):
#     print("You win!")
# elif user_choice in choices:
#     print("Computer wins!")
# else:
#     print("Invalid choice! Please restart and type rock, paper, or scissors.")


# import random
# import time

# print("--- Dice Roller Battle ---")

# playing = True
# while playing:
#     input("Press Enter to roll the dice...")
    
#     user_roll = random.randint(1, 6)
#     comp_roll = random.randint(1, 6)
    
#     print(f"You rolled: {user_roll}")
#     print("Computer is rolling...")
#     time.sleep(1) # Adds a 1-second dramatic pause
#     print(f"Computer rolled: {comp_roll}")
    
#     if user_roll > comp_roll:
#         print("You win this round!")
#     elif comp_roll > user_roll:
#         print("Computer wins this round!")
#     else:
#         print("It's a draw!")
        
#     again = input("Play again? (y/n): ").lower()
#     if again != 'y':
#         playing = False

# print("Thanks for playing!")

# print("--- Haunted Castle Adventure ---")
# print("You stand in front of a dark castle. The grand door is open.")

# choice1 = input("Do you enter through the 'door' or look for a 'window'? ").lower()

# if choice1 == "door":
#     print("\nYou walk into the dark hallway. A giant vampire appears!")
#     choice2 = input("Do you 'fight' or 'run'? ").lower()
    
#     if choice2 == "run":
#         print("\nYou safely escape out the door. You live to see another day! (Good Ending)")
#     else:
#         print("\nYou tried to fight a vampire with no weapons? Game Over! (Bad Ending)")

# elif choice1 == "window":
#     print("\nYou climb through the window and land directly inside the treasure room!")
#     choice2 = input("Do you 'take' the gold or 'leave' it alone? ").lower()

    
#     if choice2 == "take":
#         print("\nTaking the gold triggers a trap! The room fills with water. Game Over! (Bad Ending)")
#     else:
#         print("\nYou leave the gold, find a safe secret exit, and escape unharmed! (Safe Ending)")

# else:
#     print("\nYou hesitated too long and a ghost scared you away! Game Over.")


#     import csv
# from datetime import datetime

# class Expense:
#     def __init__(self, amount, category, description):
#         self.amount = float(amount)
#         self.category = category
#         self.description = description
#         self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# class ExpenseTracker:
#     def __init__(self, filename="expenses.csv"):
#         self.filename = filename
#         # Ensure file exists and has a header
#         try:
#             with open(self.filename, 'x', newline='') as f:
#                 writer = csv.writer(f)
#                 writer.writerow(["Date", "Amount", "Category", "Description"])
#         except FileExistsError:
#             pass

#     def add_expense(self, expense):
#         with open(self.filename, 'a', newline='') as f:
#             writer = csv.writer(f)
#             writer.writerow([expense.date, expense.amount, expense.category, expense.description])
#         print("Expense recorded successfully!")

#     def get_summary(self):
#         total = 0.0
#         categories = {}
#         try:
#             with open(self.filename, 'r') as f:
#                 reader = csv.DictReader(f)
#                 for row in reader:
#                     amt = float(row["Amount"])
#                     total += amt
#                     categories[row["Category"]] = categories.get(row["Category"], 0.0) + amt
            
#             print(f"\n--- Total Expenses: ${total:.2f} ---")
#             for cat, amt in categories.items():
#                 print(f" * {cat}: ${amt:.2f}")
#         except FileNotFoundError:
#             print("No expenses recorded yet.")

# # Example Usage
# if __name__ == "__main__":
#     tracker = ExpenseTracker()
    
#     # Simulating adding data
#     tracker.add_expense(Expense(12.50, "Food", "Lunch at cafe"))
#     tracker.add_expense(Expense(45.00, "Transport", "Gas fill up"))
#     tracker.add_expense(Expense(8.99, "Food", "Coffee snack"))
    
#     # Generate aggregate metrics
#     tracker.get_summary()


#     import requests
# import time
# import sys

# def fetch_crypto_prices(crypto_ids=["bitcoin", "ethereum", "solana"]):
#     """Fetches real-time price trends using the CoinGecko public API."""
#     url = "https://coingecko.com"
#     params = {
#         "ids": ",".join(crypto_ids),
#         "vs_currencies": "usd",
#         "include_24hr_change": "true"
#     }
    
#     try:
#         response = requests.get(url, params=params)
#         response.raise_for_status() # Raise exception for bad HTTP status
#         return response.json()
#     except requests.exceptions.RequestException as e:
#         print(f"\nError contacting API: {e}")
#         return None

# def display_dashboard():
#     print("Fetching live market tracking data (Press Ctrl+C to exit)...")
#     try:
#         while True:
#             data = fetch_crypto_prices()
#             if data:
#                 # Clear terminal line tricks or print dividers
#                 print(f"\n--- Market Update: {time.strftime('%H:%M:%S')} ---")
#                 for coin, details in data.items():
#                     price = details.get("usd", 0)
#                     change = details.get("usd_24h_change", 0)
#                     sign = "+" if change >= 0 else ""
#                     print(f"{coin.capitalize():<12}: ${price:,.2f} ({sign}{change:.2f}%)")
            
#             # Throttle requests to respect public API rate limits
#             time.sleep(15)
#     except KeyboardInterrupt:
#         print("\nDashboard closed safely.")
#         sys.exit()

# if __name__ == "__main__":
#     display_dashboard()


#     import socket
# from datetime import datetime

# def scan_ports(target_host, ports_to_scan=[21, 22, 80, 443, 8080]):
#     print("-" * 50)
#     print(f"Scanning Target: {target_host}")
#     print(f"Time Started: {str(datetime.now())}")
#     print("-" * 50)

#     try:
#         # Resolve target hostname to IP address
#         target_ip = socket.gethostbyname(target_host)
#     except socket.gaierror:
#         print("\nHostname could not be resolved.")
#         return

#     for port in ports_to_scan:
#         # AF_INET specifies IPv4, SOCK_STREAM specifies TCP connection
#         s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         # Set a small timeout so the program doesn't hang indefinitely
#         s.settimeout(1.0)
        
#         # connect_ex returns an error code instead of raising an exception
#         result = s.connect_ex((target_ip, port))
#         if result == 0:
#             print(f"Port {port:<5}: OPEN")
#         else:
#             print(f"Port {port:<5}: Closed/Filtered")
#         s.close()


# if __name__ == "__main__":
#     # Scan localhost or a safe public test server like 'scanme.nmap.org'
#     scan_ports("localhost", [22, 80, 135, 443, 902])


#     import requests
# from bs4 import BeautifulSoup

# def scrape_news(url):
#     print(f"Fetching headlines from: {url}...")
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
#     }
    
#     try:
#         response = requests.get(url, headers=headers)
#         response.raise_for_status()
#     except requests.exceptions.RequestException as e:
#         print(f"Failed to retrieve page: {e}")
#         return []

#     soup = BeautifulSoup(response.text, 'html.parser')
#     articles = []

#     # Target specific HTML structures (using Nmap's test sandbox layout as an example)
#     # Adjust selectors according to your actual target site's HTML classes
#     for item in soup.find_all(['h1', 'h2', 'h3']):
#         title_text = item.get_text(strip=True)
#         link_tag = item.find('a')
        
#         if title_text and len(title_text) > 10:  # Filter out short menu items
#             link_url = link_tag['href'] if link_tag and link_tag.has_attr('href') else "No Link Available"
#             articles.append({
#                 "title": title_text,
#                 "url": link_url
#             })
            
#     return articles

# if __name__ == "__main__":
#     # Using Nmap's public test sandbox domain
#     target_site = "https://nmap.org"
#     scraped_data = scrape_news(target_site)
    
#     print(f"\nFound {len(scraped_data)} notable items:")
#     for i, article in enumerate(scraped_data, 1):
#         print(f"\n[{i}] {article['title']}")
#         print(f"    Link: {article['url']}")


#         import shutil
# from pathlib import Path

# def organize_folder(target_dir):
#     # Convert string path to a Path object
#     path = Path(target_dir)
    
#     if not path.exists():
#         print(f"The directory {target_dir} does not exist.")
#         return

#     # Map extensions to destination folders
#     FILE_CATEGORIES = {
#         "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp"],
#         "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".md"],
#         "Audio": [".mp3", ".wav", ".m4a", ".flac"],
#         "Videos": [".mp4", ".mkv", ".avi", ".mov"],
#         "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
#         "Scripts": [".py", ".js", ".html", ".css", ".sh"]
#     }

#     print(f"Organizing files in: {path.resolve()}")
#     moved_count = 0

#     # Iterate through all items in the directory
#     for item in path.iterdir():
#         if item.is_file():
#             file_ext = item.suffix.lower()
#             moved = False
            
#             # Find matching category
#             for category, extensions in FILE_CATEGORIES.items():
#                 if file_ext in extensions:
#                     dest_folder = path / category
#                     dest_folder.mkdir(exist_ok=True)
#                     # Prevent overwriting existing files
#                     dest_path = dest_folder / item.name
#                     if dest_path.exists():
#                         dest_path = dest_folder / f"copy_{item.name}"
                        
#                     shutil.move(str(item), str(dest_path))
#                     print(f"Moved: {item.name} -> {category}/")
#                     moved_count += 1
#                     moved = True
#                     break
            
#             # Group uncategorized files
#             if not moved:
#                 misc_folder = path / "Others"
#                 misc_folder.mkdir(exist_ok=True)
#                 shutil.move(str(item), str(misc_folder / item.name))
#                 print(f"Moved: {item.name} -> Others/")
#                 moved_count += 1

#     print(f"\nCleanup complete! Total files organized: {moved_count}")

# if __name__ == "__main__":
    
#     test_path = "./sandbox_downloads"
#     Path(test_path).mkdir(exist_ok=True)
#     (Path(test_path) / "test_report.pdf").touch()
#     (Path(test_path) / "vacation_pic.jpg").touch()
#     organize_folder(test_path)

# import asyncio
# import functools
# import logging
# import time
# from typing import AsyncGenerator, Callable, Any, Dict, List
# from dataclasses import dataclass, field

# # Setup structural logging
# logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
# logger = logging.getLogger(__name__)

# # --- 1. METACLASS ARCHITECTURE (NEW) ---
# class EnforceTypeHintsMeta(type):
#     """A strict metaclass that validates that all defined methods have type hints."""
#     def __new__(cls, name: str, bases: tuple, dct: dict) -> Any:
#         for attr_name, attr_value in dct.items():
#             # Check only callable methods (ignoring private/dunder methods)
#             if callable(attr_value) and not attr_name.startswith("__"):
#                 annotations = attr_value.__annotations__
#                 if 'return' not in annotations:
#                     raise TypeError(f"Architecture violation: Method '{attr_name}' in class '{name}' is missing a return type hint.")
#                 if len(annotations) <= 1 and attr_value.__code__.co_argcount > 1:
#                     raise TypeError(f"Architecture violation: Method '{attr_name}' in class '{name}' is missing argument type hints.")
#         return super().__new__(cls, name, bases, dct)

# # --- 2. ADVANCED METAPROGRAMMING: DECORATOR ---
# def async_timed(func: Callable[..., Any]) -> Callable[..., Any]:
#     """An asynchronous execution timer decorator that preserves function metadata."""
#     @functools.wraps(func)
#     async def wrapper(*args: Any, **kwargs: Any) -> Any:
#         start_time = time.perf_counter()
#         logger.info(f"Starting execution of '{func.__name__}'")
#         try:
#             return await func(*args, **kwargs)
#         finally:
#             total_time = time.perf_counter() - start_time
#             logger.info(f"Finished '{func.__name__}' in {total_time:.4f} seconds")
#     return wrapper

# # --- 3. DATA LAYER WITH TYPE HINTING ---
# # @dataclass(frozen=True)
# # class DataPayload:
# #     """An immutable data record utilizing static typing guidelines."""
# #     task_id: int
# #     payload_type: str
# #     metadata: Dict[str, Any] = field(default_factory=dict)

# # --- 4. RESOURCE MANAGEMENT: CONTEXT MANAGER ---
# class ManagedQueueContext(metaclass=EnforceTypeHintsMeta):
#     """An asynchronous context manager managing lifecycle states using our strict metaclass."""
#     def __init__(self, maxsize: int = 10) -> None:
#         self.maxsize = maxsize
#         self.._queue: asyncio.Queue[DataPayload] | None = None

#     async def __aenter__(self) -> asyncio.Queue[DataPayload]:
#         logger.info("Initializing managed execution queue infrastructure...")
#         self._queue = asyncio.Queue(maxsize=self.maxsize)
#         return self._queue

#     async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
#         logger.info("Tearing down queue infrastructure and flushing memory allocations.")
#         if exc_type:
#             logger.error(f"Context exited with an unhandled exception: {exc_val}")

# # --- 5. ASYNC CONCURRENCY ENGINE WITH STRUCTURAL MATCHING ---

# class DataProcessingEngine(metaclass=EnforceTypeHintsMeta):
#     """Concurrently produces and processes intensive streams, validated by EnforceTypeHintsMeta."""
    
#     def __init__(self, queue: asyncio.Queue[DataPayload]) -> None:
#         self.queue = queue

#     async def stream_generator(self, limit: int) -> AsyncGenerator[DataPayload, None]:
#         """An asynchronous generator yielding varying data packets dynamically."""
#         for i in range(1, limit + 1):
#             await asyncio.sleep(0.1)  # Simulating network latency
#             # Alternating payload types to showcase structural pattern matching
#             p_type = "SensorTelemetrics" if i % 2 == 0 else "AlertSystem"
#             meta = {"alert_level": "CRITICAL"} if p_type == "AlertSystem" else {"voltage": 220}
#             yield DataPayload(task_id=i, payload_type=p_type, metadata=meta)

#     async def producer(self, total_items: int) -> None:
#         """Asynchronously streams data points directly into the processing pipeline queue."""
#         async for item in self.stream_generator(total_items):
#             await self.queue.put(item)
#             logger.info(f"Produced payload for Task ID: {item.task_id} ({item.payload_type})")
        
#         await self.queue.put(None)  # type: ignore

#     @async_timed


#     async def main() -> None:
#     async with ManagedQueueContext(maxsize=5) as data_queue:
#         engine = DataProcessingEngine(queue=data_queue)
        
#         producer_task = asyncio.create_task(engine.producer(total_items=6))
#         consumer_tasks = [
#             asyncio.create_task(engine.consumer(worker_id=1)),
#             asyncio.create_task(engine.consumer(worker_id=2))
#         ]
        
#         await asyncio.gather(producer_task)
#         await data_queue.join()  
        
#         for task in consumer_tasks:
#             task.cancel()

# if __name__ == "__main__":
#     asyncio.run(main())

#     async def consumer(self, worker_id: int) -> None:
#         """Consumes batches safely and routes them via Structural Pattern Matching."""
#         while True:
#             item = await self.queue.get()
            
#             if item is None:
#                 await self.queue.put(None)  # type: ignore
#                 self.queue.task_done()
#                 break
                
#             try:
#                 # --- STRUCTURAL PATTERN MATCHING (NEW) ---
#                 match item:
#                     case DataPayload(payload_type="AlertSystem", metadata={"alert_level": "CRITICAL"}):
#                         logger.warning(f"🚨 Worker #{worker_id} TRIGGERED IMMEDIATE ESCALATION for Critical Task {item.task_id}!")
                        
#                     case DataPayload(payload_type="SensorTelemetrics", metadata={"voltage": v}) if v > 200:
#                         logger.info(f"⚡ Worker #{worker_id} routing high voltage telemetry ({v}V) for Task {item.task_id}")
                        
#                     case DataPayload(payload_type=str() as p_type):
#                         logger.info(f"📦 Worker #{worker_id} handling baseline protocol for {p_type} (Task {item.task_id})")
                        
#                     case _:
#                         logger.error(f"❌ Unknown structural format received for Task {item.task_id}")
                        
#                 await asyncio.sleep(0.25)  
#             except Exception as err:
#                 logger.error(f"Worker #{worker_id} failed on Task ID {item.task_id}: {err}")
#             finally:
#                 self.queue.task_done()


#   if item is None:
#                 await self.queue.put(None)  # type: ignore
#                 self.queue.task_done()
#                 break               
# import random

# # Generate a random number between 1 and 20
# secret_number = random.randint(1, 20)
# attempts = 0

# print("I am thinking of a number between 1 and 20.")

# while True:
#     guess = int(input("Take a guess: "))
#     attempts += 1
    
#     if guess < secret_number:
#         print("Too low! Try again.")
#     elif guess > secret_number:
#         print("Too high! Try again.")
#     else:
#         print(f"Correct! You found it in {attempts} attempts.")
#         break

# number = 7

# if number % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# x = 10
# y = 5
# name = "Alice"

# # Basic arithmetic
# total = x + y

# # Printing variables (using an 'f-string' to mix text and variables)
# print(f"Hi {name}, the total of {x} + {y} is {total}.")

# from contextlib import contextmanager

# @contextmanager
# def managed_resource(name: str):
#     print(f"Opening {name}")
#     try:
#         yield name.upper()
#     finally:
#         print(f"Closing {name}")

# with managed_resource("database") as db:
#     print(f"Working with {db}")

# # List comprehension: square only even numbers
# numbers = [1, 2, 3, 4, 5, 6]
# even_squares = [n**2 for n in numbers if n % 2 == 0]  # [4, 16, 36]

# # Generator expression: memory-efficient sum
# large_sum = sum(n**2 for n in range(1_000_000))


# import time
# from functools import wraps

# def timer(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         start = time.perf_counter()
#         result = func(*args, **kwargs)
#         print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
#         return result
#     return wrapper

# @timer
# def slow_task():
#     time.sleep(0.5)

# slow_task()



# from dataclasses import dataclass

# @dataclass
# class Task:
#     title: str
#     priority: int = 1
#     completed: bool = False

#     def complete(self) -> None:
#         self.completed = True

# item = Task("Refactor API", priority=2)
# item.complete()
# print(item)  # Task(title='Refactor API', priority=2, completed=True)







from collections import Counter, defaultdict

# Count frequencies cleanly
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = Counter(words)  # Counter({'apple': 3, 'banana': 2, 'cherry': 1})

# Group items without checking if keys exist first
grouped = defaultdict(list)
for word in words:
    grouped[len(word)].append(word)
