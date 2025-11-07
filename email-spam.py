import string
import pandas as pd
import numpy as np


import nltk 
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression




dataframe  = pd.read_csv("spam_ham_dataset.csv")


stemmer = PorterStemmer()
corpus = []

#print(stemmer.stem("running"))


stopwords_set = set(stopwords.words("english"))

for i in range(len(dataframe)):
    text = dataframe['text'].iloc[i].lower()
    text = text.translate(str.maketrans('','',string.punctuation)).split()
    text = [stemmer.stem(word) for word in text if word not in stopwords_set]
    text = ' '.join(text)
    corpus.append(text)

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(corpus).toarray()
y = dataframe.label_num

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = LogisticRegression()
model.fit(X_train,y_train)

print(model.score(X_test,y_test))


email_to_classify = """Get 30% off your next purchase with our exclusive holiday discount. Offer valid until Sunday!
"""

email_text = email_to_classify.lower()
email_text = email_text.translate(str.maketrans('','',string.punctuation)).split()
email_text = [stemmer.stem(word) for word in email_text if word not in stopwords_set]
email_text = ' '.join(email_text)

email_corpus = [email_text]

X_email = vectorizer.transform(email_corpus).toarray()

prediction = model.predict(X_email)



if prediction[0] == 1:
    print("The email is spam.")
else:
    print("The email is not spam.")




"""print(corpus[0])




print(dataframe)


dataframe['text'] = dataframe['text'].apply(lambda x : x.replace('\r\n',' '))
print(dataframe.info())

"""

