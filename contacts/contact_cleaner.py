def clean_contacts(contacts):
    cleaned = []
    count = set()

    for name in contacts:
        cleanse = name.strip()
        key = cleanse.casefold()

        if cleanse == "":
            continue

        if key not in count:
            count.add(key)
            cleaned.append(cleanse)

    return cleaned


contacts = [" Ali ", "ALI", "ali", "Sara", "SARA", "Omar"]

print(clean_contacts(contacts))
print(clean_contacts([]))
print(clean_contacts([" ", "", "   "]))