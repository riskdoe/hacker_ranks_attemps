def is_pangram(st):
    letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    st = st.lower()
    
    for letter in st:
        if letter in letters:
            letters.remove(letter)

    
    if len(letters) == 0:
        return True
    return False

#this one snapped me with upper case letters
#just make everything lower