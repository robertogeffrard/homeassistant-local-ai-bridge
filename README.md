# Local AI Bridge

Local AI Bridge is a Home Assistant custom integration that lets Assist send conversation requests to your own AI backend over HTTP.

The integration doesn't include an AI model. Its only job is to forward messages from Home Assistant to your backend and return the response. This makes it easy to connect Home Assistant to projects like Ultron or any other custom AI service.

## Features

- Works with Home Assistant Assist
- Simple HTTP API
- Configurable backend URL
- Supports custom conversation agents
- Runs entirely on your local network

## How It Works

```
Home Assistant
      │
      ▼
Local AI Bridge
      │
POST /chat
      │
      ▼
Your AI Backend
      │
      ▼
Home Assistant
```

## API

### Request

```http
POST /chat
```

```json
{
  "message": "Hello"
}
```

### Response

```json
{
  "response": "Hello!"
}
```

## Installation

1. Copy the `local_ai_bridge` folder into:

```
config/custom_components/
```

2. Restart Home Assistant.

3. Go to **Settings → Devices & Services**.

4. Add the **Local AI Bridge** integration.

5. Enter the URL of your backend. (http://YOUR_IPV4_:8000)

Example:

```
http://192.168.1.100:8000
```

6. Create or edit an Assist voice assistant and choose **Local AI Bridge** as the conversation agent.

## Project Structure

```
custom_components/
└── local_ai_bridge/
    ├── __init__.py
    ├── api.py
    ├── config_flow.py
    ├── const.py
    ├── conversation.py
    ├── manifest.json
    └── strings.json
```

## Example Backends

Local AI Bridge can work with any service that accepts:

```json
{
  "message": "..."
}
```

and returns:

```json
{
  "response": "..."
}
```

Examples include:

- Ultron (Voice assistant project)
- FastAPI applications
- Ollama-based APIs
- Custom Python services

## Future Improvements

- Streaming responses
- Conversation history
- Better error reporting
- Integration options page
- HACS support

## License

MIT