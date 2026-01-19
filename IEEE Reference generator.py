from datetime import datetime, date 

###### DATE AND TIME
month = datetime.now().strftime("%b") 
day = date.today() 
year = day.year

date_generated = f"{str(month)}. {str(day.day)}, {str(year)}"
print(date)

###### IEEE FORMATTING
def authors_on_website():
    print("\n==========AUTHOR(S) ON WEBSITE==========") 
    authors = input("Enter all authors (First Last, First Last...): ").title().split(",") 
    formatted_authors = [] 
    for author in authors: first, last = author.strip().split() 
    formatted_authors.append(f"{first[0]}. {last}") 
    authors_str = ", ".join(formatted_authors) 
    article_title = input("Enter article title here: ") 
    website = input("Enter company name here: ").title() 
    today = date.today().strftime("%d %b %Y") 
    date_accessed = f"Accessed: {today}" 
    website_url = input("Enter website URL here: ") 
    reference = f"{authors_str}, \"{article_title},\" " f"{website}.com, {date_accessed}. [Online]. Available: {website_url}"
    print("\nGenerated IEEE Reference:") 
    print(reference)

def company_written_blog():
    print("\n==========COMPANY WRITTEN ARTICLE ON WEBSITE==========")
    company_name = input("Enter company here: ").title()
    article_title = input("Enter article title here: ")
    date_accessed = f"(Accessed: {date_generated})."
    website_url = input("Enter website URL here: ")
    reference = f'{company_name}. "{article_title}." {date_accessed} [Online] {company_name}. Available: {website_url}'
    print(reference)




print("IEEE REFERENCE GENERATOR") 
print("SELECT YOUR OPTION:") 
print("===============================") 
print("1 | WEBPAGE") 
print("2 | Company written blog on website:") 

choice = input("Enter your choice (1-2): ") 
if choice == "1":
    while True:
        sub_choice = input("Was your article written by a human or company?").lower()
        if sub_choice == "human":
            authors_on_website()
        elif sub_choice == "company":
            company_written_blog()
        elif sub_choice == "q":
            print("Exiting...")
            break
        else:
            print("Input not recognised")
