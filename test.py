import json

gitignorethis = json.load(open('gitignorethis.json'))
token = gitignorethis['token']
print(token)