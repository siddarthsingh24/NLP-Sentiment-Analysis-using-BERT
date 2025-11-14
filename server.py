from flask import Felask, render_template, request
from SentimentAnalysis.sentiment_analysis import sentiment_analyzer
import json

app = Flask("Sentiment Analyzer")

@app.route("/sentimentAnalyzer")
def sent_analyzer():
    text_to_analyze = request.args.get('textToAnalyze')
    
    # Get the sentiment analysis response
    response_str = sentiment_analyzer(text_to_analyze)
    response = json.loads(response_str)
    
    # Extract polarity and sentiment type
    polarity = response['result']['polarity']
    sentiment_type = response['result']['type']
    
    # Return formatted response
    return "The given text has been identified as {} with a polarity score of {}.".format(sentiment_type.upper(), polarity)

@app.route("/")
def render_index_page():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)