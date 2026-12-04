def age_filter(value, *ages):


    # تبدیل ورودی‌ها به عدد

    ages = list(map(int, ages))


    #حذف سن‌های کمتر از value

    filtered_values = list(filter(lambda x: x >= value, ages))



    #تبدیل سن‌های باقی‌مانده طبق دسته‌بندی خواسته‌شده


    def categorize_age(age):
        if age < 40:
            return "Young"
        elif age < 65:
            return "Middle-aged"
        else:
            return "Old"

    categorized = list(map(categorize_age, filtered_values))

    return categorized



#چاپ خروجی
result = age_filter(5, 4, 18, 30, 65, 50, 25, 36)
print(result)