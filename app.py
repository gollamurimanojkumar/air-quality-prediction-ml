from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Include your check_aqi function here
def check_aqi(city):
    api_key = "b69150ca23658918d357d8ca70fddd3abee132f4"  # Replace this with your actual API key
    url = f"https://api.waqi.info/feed/{city}/?token={api_key}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad requests

        json_data = response.json()
        if 'data' in json_data and 'aqi' in json_data['data']:
            aqi = json_data['data']['aqi']
            return f"The Air Quality Index (AQI) in {city} is {aqi}, which is " + category_name(aqi) + "."
        else:
            return "Error: Invalid data received from the API."
    except requests.exceptions.HTTPError as errh:
        return "HTTP Error:", errh
    except requests.exceptions.ConnectionError as errc:
        return "Error Connecting:", errc
    except requests.exceptions.Timeout as errt:
        return "Timeout Error:", errt
    except requests.exceptions.RequestException as err:
        return "Error:", err

# Helper function to get air quality category
def category_name(aqi):
    category_1 = "Details: Air quality is considered satisfactory."
    category_2 = "Details: Air quality is acceptable."
    category_3 = "Details: Members of sensitive groups may experience health effects."
    category_4 = "Details: Everyone may begin to experience health effects."
    category_5 = "Details: Health warnings of emergency conditions."
    category_6 = "Details: Health alert: everyone may experience more serious health effects."
    source_info = "\nSource: World Air Quality Index Project and originating EPA"

    if aqi <= 50:
        return "good.\n" + category_1 + source_info
    elif aqi <= 100:
        return "moderate.\n" + category_2 + source_info
    elif aqi <= 150:
        return "unhealthy for sensitive groups.\n" + category_3 + source_info
    elif aqi <= 200:
        return "unhealthy.\n" + category_4 + source_info
    elif aqi <= 300:
        return "very unhealthy.\n" + category_5 + source_info
    else:
        return "hazardous.\n" + category_6 + source_info

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        city = request.form['city']
        aqi_info = check_aqi(city)
        return render_template('index.html', aqi_info=aqi_info, city=city)
    return render_template('index.html', aqi_info=None)

if __name__ == '__main__':
    app.run(debug=True)
