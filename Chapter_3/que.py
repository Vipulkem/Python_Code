letter = '''Dear <|name|>,
            You are selected
            <|Date|>'''

print(letter.replace("<|name|>","Vipul").replace("<|Date|>","24/Nov/2025"))
# chaining of replace function