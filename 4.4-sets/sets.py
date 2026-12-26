# A list keeps everything, even repeats
attendees = ["Anna", "Mike", "Anna", "Sophie", "Mike", "Anna"]
print(len(attendees))

# A set keeps one of each
unique = set(attendees)
print(len(unique))
print(sorted(unique))

unique.add("Leo")
unique.add("Anna")
print(len(unique))
print("Sophie" in unique)

# Two workshops: who's in which?
drawing = {"Anna", "Mike", "Sophie"}
music = {"Mike", "Leo", "Sophie", "Emma"}

print(sorted(drawing | music))
print(sorted(drawing & music))
print(sorted(drawing - music))
print(sorted(drawing ^ music))
