text_message = input("Please enter your text: ")

#  حذف ویرگول
clean_text1 = text_message.replace(",", "")

#  حذف نقطه
clean_text2 = clean_text1.replace(".", "")
print(clean_text2)
clean_text3 = clean_text2.lower()

#  جدا کردن کلمات
splited_text = clean_text3.split()
print(splited_text)

#  مرتب سازی
splited_text.sort()
print(splited_text)

#  ساخت رشته جدید
new_string = " ".join(splited_text)
print(new_string)
#  پیدا کردن وسط جمله
mid = len(new_string) // 2

#  گرفتن از وسط تا آخر
mid = new_string.find(" ", mid) + 1
half_text = new_string[mid:]
print(half_text)
#  برعکس کردن رشته
reverse_text = half_text[::-1]
print(reverse_text)



