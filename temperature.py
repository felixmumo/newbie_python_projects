# AI-Based Temperature Advisor
# Developed for Kenya Meteorological Department

# Prompt user to enter the current temperature
temperature = float(input("Enter current temperature (°C): "))

# Determine advice based on temperature range
if temperature < 15:
    advice = "It’s cold — wear a jacket."
elif 15 <= temperature <= 25:
    advice = "The weather is pleasant — enjoy your day."
elif 26 <= temperature <= 35:
    advice = "It’s warm — stay hydrated."
else:
    advice = "It’s hot — avoid outdoor activities."

# Display results
print("\nTemperature:", temperature, "°C")
print("AI Advice:", advice)
print("Advice generated successfully!")