entry = "Daniel, I struck at 6:10 because you texted your mother 'basically up' at 6:04, and she believed you — she's in your kitchen now, tea made, timing how long 'basically' takes."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
