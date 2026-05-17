import httpx
from bs4 import BeautifulSoup
from urllib.parse import urlparse 
 
def is_valid_url(inputData: str) -> bool: 
    url = urlparse(inputData) 
    checks = (
        isinstance(inputData, str), 
        bool(inputData),
        inputData.strip() == inputData,
        " " not in inputData, 
        url.scheme in ("http", "https"), 
        bool(url.netloc), 
        "." in url.netloc
    )
    return all(checks)


def get_text_form_url(url: str): 
    if not is_valid_url(url): 
        raise ValueError("This is not url, please make shure the url is correct")
    try: 
        responde = httpx.get(url)
        responde.raise_for_status()
        return { 
            "text": responde.text, 
            "content_type": responde.headers.get("content-type", "")
        }
    except httpx.RequestError as err: 
        raise RuntimeError(f"Netowrk time error {url}, type of error: [ {err} ]") from err
    except httpx.HTTPStatusError as err:
        raise RuntimeError(f"Error on requesting {url}, type of error: [ {err} ]") from err 
    

def parse_to_text_res(data: dict): 
    types_of_con = {
        "html":"html.parser", 
        "xml":"xml"
    } 

    for types_k, types_y in types_of_con.items(): 
        if types_k in data["content_type"]: 
            return BeautifulSoup(data["text"], types_y)
        
    return None

def select_items(soup, item, many=False): 
   def clean(el): 
       return el.get_text(strip=True) if el else None
   
   if many: 
       return [clean(el) for el in soup.select(item) if el]
   else: 
       return clean(soup.select_one(item))