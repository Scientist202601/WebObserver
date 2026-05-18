import scrapyMechanzie 
import FileMechanize 
import gteDataFromWeb
import httpx
import time 

# ============================================
# WebObserver
# Status: UNDER DEVELOPMENT
#
# This project is currently in active development.
# Architecture, modules, and functionality
# may change during future updates.
# ============================================

def status_code_converter(responde): 
    status_codes = { 
    200: "OK - everything is working correctly",
    201: "Created - resource successfully created",
    204: "No Content - request successful but no data returned",
    301: "Moved Permanently - resource moved",
    302: "Found - temporary redirect",
    304: "Not Modified - cached version valid",
    400: "Bad Request - invalid request",
    401: "Unauthorized - login required",
    403: "Forbidden - blocked or protected",
    404: "Not Found - page does not exist",
    408: "Request Timeout - server did not respond",
    429: "Too Many Requests - rate limited / bot detected",
    500: "Internal Server Error",
    502: "Bad Gateway - proxy error",
    503: "Service Unavailable - server down or overloaded",
    504: "Gateway Timeout - server timeout"
    }
    return status_codes.get(responde.status_code, f"Unknow error {responde.status_code}")


def get_user_data_to_init_make_proces(): 
    url = input("Enter url to obsearve: ")
    many_ele = input("You want obsearve many elements: ").lower() == "true"
    list_of_elements_to_watch = []
    while True: 
        elements = input("Please specyfi your html elements like in Js: ") 
        if elements == "End": 
            break
        list_of_elements_to_watch.append(elements)
    return scrapyMechanzie.make_proces_geting_data(url, many_ele , *list_of_elements_to_watch)

def load_data_to_make_proces(): 
    path_to_file = input("Name of file: ") 
    old = FileMechanize.get_data_from_file(path_to_file)
    new = get_user_data_to_init_make_proces()
    change = set(old) ^ set(new) 
    for changet_item in change: 
        print(f"The hagent item: {changet_item}")
    if change: 
        FileMechanize.save_data_to_file(path_to_file, new, "w")
        print("The new data is saved to file")
    
def new_file_and_make_proces(): 
    data_get = get_user_data_to_init_make_proces()
    path_to_file = input("Name of new file: ")
    FileMechanize.save_data_to_file(path_to_file, data_get, "x")

def watch_on_live_data(): 
    seconds = int(input("Please enter hpw may second: "))
    print("To stop plese enter Ctrl+C")
    config = get_user_data_to_init_make_proces()
    old_data = scrapyMechanzie.make_proces_geting_data(*config)
    while True: 
        new_data = scrapyMechanzie.make_proces_geting_data(*config)
        if set(new_data) ^ set(old_data):
            new_data = old_data 
        time.sleep(seconds)

def make_test_on_web():  
    url_to_test = ""
    while not gteDataFromWeb.is_valid_url(url_to_test):
        url_to_test = input("Url to make test: ") 
    try: 
        start = time.time()
        test_req = httpx.get(url_to_test, timeout=5)
        end = time.time()
        print(f"Status responde: {status_code_converter(test_req)}")
        print(f"Responde time: {end-start}")
        print(f"Content-length: {len(test_req.text)}")
        print(f"Server: {test_req.headers.get('server')}")
        if test_req.history: 
            print("Redirect detected")
        headres = str(test_req.headers).lower()
        if "cloudflare" in headres:
             print("Cloudflare detected")
    except Exception as e: 
        print(f"Error {e}")


def menu_user():  
    print("1.Make test of data to observe")
    print("2.Load data from file and check diference")
    print("3.Crate file and save data from web")
    print("4.Watch on live data from web")
    print("5.Make test to see can you get access on specific web")
    print("6.Exit")

    user_res = int(input("> "))

    match user_res:
        case 1: 
            print(get_user_data_to_init_make_proces())
        case 2: 
            load_data_to_make_proces()
        case 3: 
            new_file_and_make_proces()
        case 4: 
            watch_on_live_data()
        case 5: 
            make_test_on_web()
        case 6: 
            print("Have nice day :)")
            time.sleep(3)
            exit(0)

if __name__ == "__main__": 
    menu_user()