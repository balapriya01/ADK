A quick catch

When I was trying to say hi to my agent, it was returing me something like this

{
"date": "string",
"time": "string",
"description": "string",
"with_whom": "string"
}

I corrected my prompt multiple times, but it did not work and lastly I came to know that it is not possible while using the {output_schema} parameter.

The output_schema parameter forces every single reply from the agent into a JSON format. It cannot generate a simple text greeting like "Hello, how can I help you?" because that is not a valid CalendarEvent JSON

You must choose one of two paths for your agent:

1. A Conversational Agent that USES a tool. (This is something I was doing while implementing strict JSON wala rule).
2. A Strict Data Extractor that ONLY outputs JSON. (This is what I have now).

Therefore after this, as soon as the adk launched, I gave my details direclty to create a calender event, and this is how it came out

{
"date": "2025-10-03",
"time": "15:00",
"description": "Discuss O2O models",
"with_whom": "Manik"
}


 output_key="calender_event_details"
 The event we will generate will saved in a state named "calender_event_details".