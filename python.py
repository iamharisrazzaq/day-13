a="!!!Haris!!!"
print(len(a))
# len function string ki length ko count kar deta hai.
print(a)
print(a.upper())
# upper function string ko upper case me convert kar deta hai.
print(a.lower())
# lower function string ko lower case me convert kar deta hai.
print(a.strip("!"))
# strip function string ke starting aur ending me jo bhi character diya jaye usko remove kar deta hai.
print(a.replace("Haris", "Talha"))
# replace function string me jo bhi character diya jaye usko replace kar deta hai.other character ke sath.
heading="Hello World"
print(heading.capitalize())
# just first letter ko capital kar deta hai capitalize me.
print(heading.split())
# just string ko split kar deta hai space ke basis pe split me.
print(heading.center(15, "*"))
# just string ko center kar deta hai aur left aur right me * add kar deta hai center me.
print(heading.count("o"))
# just string me kitni baar o hai count kar deta hai count me.
print(heading.startswith("Hello"))
# just check karta hai ki string ka starting word kya hai.
print(heading.endswith("World"))
# just check karta hai ki string ka ending word kya hai.
print(heading.isalnum())
# A-Z,a-z,0-9 space allowed nahi hoti isalnum me. 
print(heading.isalpha())
# just alphabets allowed hoti hai isalpha me.
print(heading.islower())
# just lower case allowed hoti hai islower me.
print(heading.isupper())
# just upper case allowed hoti hai isupper me. 
print(heading.isprintable())
# just printable characters allowed hoti hai isprintable me.
str2="  "
print(str2.isspace())
# just space allowed hoti hai isspace me.
print(heading.istitle())
# just first letter capital allowed hoti hai istitle me.
print(heading.swapcase())
# just upper case ko lower case me aur lower case ko upper case me convert kar deta hai swapcase me.