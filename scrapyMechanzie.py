import gteDataFromWeb

def make_proces_geting_data(url:str, many: bool, *element_of_web): 
    resoult = []
    web = gteDataFromWeb.get_text_form_url(url)
    soup = gteDataFromWeb.parse_to_text_res(web)
    for element in element_of_web:
        item = gteDataFromWeb.select_items(soup, element, many)
        resoult.extend(item)
    return resoult