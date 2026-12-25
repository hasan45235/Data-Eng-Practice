from claude_api import fetch_paginated, save_raw
path = save_raw(fetch_paginated("https://jsonplaceholder.typicode.com/comments"))
print(path)