# Title: Domain Finder
# Description: Extract just the name of a website from a full URL.
# Author: Chelsey Janne Encinas

def domain_finder(url_list):
    domain_names = []

    for url in url_list:
        parts = url.split(".")
        domain_names.append(parts[1])

    return domain_names

urls = ["www.youtube.com", "www.netflix.com"]

result = domain_finder(urls)
print(result)