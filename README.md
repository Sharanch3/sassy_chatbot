# 🤖 Sassy Chatbot

A customizable AI chatbot built with LangChain, OpenAI, and Streamlit. Choose from different personas including a sassy assistant, angry assistant, or create your own custom personality!

## ✨ Features

- 🎭 **Multiple Personas**: Switch between pre-defined personalities or create custom ones
- 💬 **Interactive Chat**: Real-time conversation with memory
- ⚙️ **Customizable Settings**: Adjust temperature and token limits
- 🔄 **Reset Functionality**: Clear conversation history anytime
- 🎨 **Clean UI**: Modern Streamlit interface


## DEMO:
-> **URL**: (https://sassychatbot.streamlit.app/)


## 🚀 Quick Start (Local Development)

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd sassy-chatbot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_openai_api_key_here
```

4. **Run the application**

For Streamlit UI:
```bash
streamlit run app.py
```

For command-line chat:
```bash
python chatbot.py
```

## ☁️ Deploying to Streamlit Cloud

### Step 1: Prepare Your Repository

1. Create a new GitHub repository
2. Push your code with these files:
   - `app.py` (Streamlit app)
   - `chatbot.py` (Core chatbot logic)
   - `requirements.txt`
   - `README.md`
   - `.gitignore` (important: exclude `.env` file!)

### Step 2: Set Up Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository, branch, and `app.py` as the main file

### Step 3: Configure Secrets (API Key)

**IMPORTANT**: Never commit your API key to GitHub!

In Streamlit Cloud:
1. Go to your app settings (click the menu ☰ → Settings)
2. Navigate to "Secrets" section
3. Add your OpenAI API key in TOML format:

```toml
OPENAI_API_KEY = "sk-your-actual-api-key-here"
```

4. Click "Save"

### Step 4: Deploy

Click "Deploy!" and wait for your app to build and launch.

## 📦 Project Structure

```
sassy-chatbot/
│
├── app.py              # Streamlit web interface
├── chatbot.py          # Core chatbot logic and CLI
├── requirements.txt    # Python dependencies
├── .env               # Local API key (DO NOT COMMIT)
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## 🔐 Security Best Practices

- ✅ Never commit `.env` files to version control
- ✅ Use Streamlit secrets for cloud deployment
- ✅ Add `.env` to `.gitignore`
- ✅ Rotate API keys if accidentally exposed
- ✅ Set usage limits on your OpenAI account

## ⚙️ Configuration

### Available Settings

- **Max Tokens**: Control response length (50-200)
- **Temperature**: Adjust creativity (0.0-2.0)
  - Lower = More focused and deterministic
  - Higher = More creative and random

### Personas

1. **Sassy Assistant**: Fed up and sarcastic
2. **Angry Assistant**: Yells in all caps
3. **Helpful Assistant**: Friendly and supportive
4. **Custom**: Create your own personality!

## 💰 Cost Considerations

This chatbot uses OpenAI's API, which has usage costs:
- GPT-4o-mini is used by default (cost-effective)
- Monitor usage in your OpenAI dashboard
- Set up usage limits to avoid unexpected charges

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- **Local**: Ensure `.env` file exists with your API key
- **Cloud**: Check that secrets are properly configured in Streamlit Cloud

### "Module not found" errors
- Run `pip install -r requirements.txt`
- Ensure all dependencies are listed in `requirements.txt`

### App crashes on Streamlit Cloud
- Check logs in Streamlit Cloud dashboard
- Verify secrets are correctly formatted
- Ensure Python version compatibility

## 📝 License

MIT License - feel free to use and modify!

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

---

Made with ❤️ using Streamlit, LangChain, and OpenAI
