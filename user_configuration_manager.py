test_settings = {
    'theme': 'dark',
    'notifications': 'enabled',
    'volume': 'high'
}

def add_setting(dictionary, tupla):
    key, value = tupla
    key = key.lower()
    value = value.lower()
    if key in dictionary:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    dictionary[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(dictionary, tupla):
    key, value = tupla
    key = key.lower()
    value = value.lower()
    if key in dictionary:
        dictionary[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(dictionary, key):
    key = key.lower()
    if key in dictionary:
        dictionary.pop(key)
        return f"Setting '{key}' deleted successfully!"
    return 'Setting not found!'

def view_settings(dictionary):
    if not dictionary:
        return 'No settings available.'
    result = 'Current User Settings:\n'
    for key, value in dictionary.items():
        result += f'{key.capitalize()}: {value}\n'
    return result

print(view_settings(test_settings))
print(add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark')))
print(add_setting({'theme': 'light'},('volume', 'high')))
print(update_setting({'theme': 'light'},('volume', 'high')))
print(delete_setting({'theme': 'light', 'language': 'English'}, 'theme'))
