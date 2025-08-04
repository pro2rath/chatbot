import random

# Casual replies for greetings
greeting_keywords = ["hi", "hello", "hey", "yo", "hola", "sup", "what's up","hai","bye"]
random_replies = [
    "Hey there!", "Hello! How can I help you today?", "Yo!", "Hi! Ask me anything about your bike.",
    "Need help with your ride?", "Let’s fix some bikes!", "Always wear a helmet!",
    "Service your bike regularly!", "Happy riding!", "Keep your bike happy too!", "Nice to see you!"
]

# Keyword-based 50 bike issues
bike_responses = {
    "engine": "Let the engine cool down. Check coolant level and radiator fan.",
    "overheat": "This might be due to low coolant or blocked airflow.",
    "oil": "Low oil? Refill it with good quality engine oil.",
    "brake": "Check brake pads and fluid. Replace if worn out.",
    "clutch": "Adjust or tighten the clutch cable.",
    "tyre": "Use a puncture kit or replace the tube.",
    "battery": "Battery might be low. Recharge or replace it.",
    "horn": "Check the horn wire or replace the unit.",
    "headlight": "Replace the bulb or check the fuse.",
    "gear": "Lubricate gear shaft and check clutch cable.",
    "smoke": "Smoke from exhaust? Might be oil burn. Check piston and oil.",
    "start": "Bike not starting? Check spark plug and fuel.",
    "chain": "Tighten and oil the chain.",
    "knock": "Knocking sound? Use higher octane fuel or tune ignition.",
    "fuel leak": "Check the pipe and carburetor overflow.",
    "indicator": "Replace bulb or check wiring.",
    "mirror": "Replace cracked or broken mirrors.",
    "suspension": "Check fork oil or suspension rubber.",
    "vibration": "Loose parts or unbalanced tires cause vibration.",
    "seat": "Tighten the seat bolts.",
    "silencer": "Noisy? Could be broken baffle or loose pipe.",
    "mileage": "Low mileage? Clean air filter and tune carb.",
    "fuel gauge": "Might be stuck. Check wiring and float sensor.",
    "misfire": "Replace spark plug and clean fuel line.",
    "kick": "Check kick mechanism spring or gear inside.",
    "disc": "Disc brake stuck? Clean or change brake oil.",
    "air filter": "Clean or replace your air filter.",
    "accelerator": "Stuck throttle? Lube the throttle cable.",
    "sensor": "Side stand sensor? Try disconnecting or replacing.",
    "pull": "Bike pulling left/right? Check alignment and tires.",
    "flat": "Flat battery? Kickstart or jump it once.",
    "clutch plate": "Slipping clutch? Replace worn-out clutch plates.",
    "slip": "Slipping gear? Might need clutch tuning.",
    "speedometer": "Check the meter cable or sensor.",
    "oil leak": "Oil leak? Tighten the bolts and clean gasket.",
    "starter": "Starter motor dead? Tap it or check wiring.",
    "traffic heat": "Use fan override or idle less in traffic.",
    "overflow": "Fuel overflow? Carb might need float adjustment.",
    "lever": "Broken brake/clutch lever? Replace with OEM.",
    "radiator": "Check radiator fins and coolant level.",
    "coil": "Ignition coil failed? Replace it ASAP.",
    "ecu": "ECU fault? Needs diagnostic scan.",
    "wiring": "Loose wiring? Inspect and zip-tie connectors.",
    "spark": "Replace or clean spark plug.",
    "coolant": "Low coolant? Refill and bleed air bubbles.",
    "crank": "Crank noise? Visit mechanic urgently.",
    "lever loose": "Tighten or replace lever base nut.",
    "brake light": "Check bulb or brake switch wire.",
    "fork oil": "Leak? Refill and seal fork legs.",
    "rear brake": "Rear brake weak? Adjust drum or pads.",
    "fan": "Radiator fan not working? Replace fuse or motor."
}

def get_response(user_input):
    input_lower = user_input.lower().strip()

    # Handle greetings
    for greet in greeting_keywords:
        if greet in input_lower:
            return random.choice(random_replies)

    # Match against known bike issues
    for keyword in bike_responses:
        if keyword in input_lower:
            return bike_responses[keyword]

    return "Sorry, I couldn’t understand that. Can you be more specific about the bike issue?"
