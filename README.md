# 🎬 100 Movies Web Scraper (BeautifulSoup Project)

This project automatically collects a list of **100 movies you must watch** using Python's `requests` and `BeautifulSoup` libraries.  

The collected movie titles are saved into a text file called **movies.txt**.

---

## 📄 What This Project Does

- Sends an HTTP request to a movie ranking website  
- Parses the HTML using BeautifulSoup  
- Extracts all movie titles  
- Saves them neatly into `movies.txt`  

---

## 🛠️ Technologies Used

- Python 3  
- `requests`  
- `beautifulsoup4`  
- PyCharm (IDE)

---

## 📁 Project Structure

📦 100 Movies\
┣ 📜 main.py\
┣ 📜 movies.txt\
┣ 📜 README.md\
┗ 📜 .gitignore



---

## ▶️ How to Run the Project

1. Install required libraries:

### bash
pip install requests beautifulsoup4\
Run the script:

### bash

python main.py

After running, open movies.txt to view all movie titles.

## 📥 Output Example

1. The Godfather
2. The Dark Knight
3. The Shawshank Redemption
...
100. Life of Pi


## ⚠️ Notes
Some websites block scraping with requests.\
If the original website changes structure, update the CSS selectors in main.py.

## 🙋‍♀️ Author

**Tejaswini Madarapu**  

[🔗 LinkedIn](https://www.linkedin.com/in/tejaswini-madarapu)\
[🔗GitHub Profile](https://github.com/Tejaswini8888)\
📧 tejaswinimadarapu@gmail.com
