import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from cleantext import clean

# Download necessary NLTK data
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

# Initialize tools
stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

def text_preprocessing(text):
    # 1. Clean text using clean-text module (lowercase, remove punctuation, etc.)
    text = clean(text,
                 fix_unicode=True,
                 to_ascii=True,
                 lower=True,
                 no_line_breaks=True,
                 no_urls=True,
                 no_emails=True,
                 no_phone_numbers=True,
                 no_numbers=True,
                 no_digits=True,
                 no_currency_symbols=True,
                 no_punct=True,
                 replace_with_url="<URLs>",
                 replace_with_email="<EMAILs>",
                 replace_with_phone_number="<PHoNEs>",
                 replace_with_number="<NUMBERs>",
                 replace_with_digit="0",
                 replace_with_currency_symbol="<CURRUNCYs>"
                )

    # 2. Tokenize and remove stopwords, then apply stemming
    words = word_tokenize(text)
    cleaned_words = [stemmer.stem(w) for w in words if w not in stop_words]

    return " ".join(cleaned_words)