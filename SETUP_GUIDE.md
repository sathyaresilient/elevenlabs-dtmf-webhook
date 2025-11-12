# Complete Setup Guide: ElevenLabs IVR Navigation with DTMF

## What We Built

A Flask webhook server that enables your ElevenLabs voice agent to:
- ✅ Detect IVR systems automatically
- ✅ Send DTMF tones (button presses) to navigate IVR menus
- ✅ Track active Twilio calls
- ✅ Handle multiple calls simultaneously

## 📁 Project Structure

```
elevenlabs-dtmf-webhook/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
├── Procfile               # Deployment configuration
├── README.md              # Project documentation
├── DEPLOYMENT.md          # Detailed deployment guide
└── test_webhook.py        # Testing script
```

## 🚀 Quick Start (3 Options)

### Option 1: Deploy to Railway (RECOMMENDED - Easiest)

**Time: ~5 minutes**

1. **Create Railway account:** https://railway.app (sign up with GitHub)

2. **Deploy:**
   - New Project → "Empty Project"
   - Click "Deploy from GitHub repo"
   - Connect and select your repo (push this code to GitHub first)
   - OR use Railway CLI:
     ```bash
     npm install -g @railway/cli
     railway login
     railway init
     railway up
     ```

3. **Add environment variables in Railway:**
   - TWILIO_ACCOUNT_SID = your_sid_here
   - TWILIO_AUTH_TOKEN = your_token_here

4. **Generate domain:** Settings → Generate Domain
   - You'll get: `https://your-app.railway.app`

5. **Done!** Use this URL in ElevenLabs

---

### Option 2: Run Locally (For Testing)

**Time: ~2 minutes**

1. **Install dependencies:**
   ```bash
   cd elevenlabs-dtmf-webhook
   pip install -r requirements.txt
   ```

2. **Create .env file:**
   ```bash
   cp .env.example .env
   nano .env  # Add your Twilio credentials
   ```

3. **Run:**
   ```bash
   python app.py
   ```

4. **Test:**
   ```bash
   curl http://localhost:8080/health
   ```

5. **To make publicly accessible, use ngrok:**
   ```bash
   ngrok http 8080
   ```
   Use the ngrok URL in ElevenLabs

---

### Option 3: Deploy to Render.com

**Time: ~5 minutes**

1. Go to https://render.com
2. New → Web Service
3. Connect GitHub repo
4. Configure:
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`
5. Add environment variables
6. Deploy

---

## 🔧 Configuration Steps

### 1. Update ElevenLabs Tool

1. Go to ElevenLabs → Tools → send_dtmf
2. Edit → Edit as JSON
3. Change URL from:
   ```json
   "url": "https://placeholder-url.com/send-dtmf"
   ```
   To:
   ```json
   "url": "https://your-actual-webhook-url.com/send-dtmf"
   ```
4. Save

### 2. Configure Twilio Phone Number

1. Twilio Console → Phone Numbers → Manage → Active Numbers
2. Click your ElevenLabs phone number
3. Scroll to "Voice Configuration"
4. **Status Callback URL:**
   ```
   https://your-webhook-url.com/webhook/call-status
   ```
5. **Status Callback Events** - Check all:
   - ✅ Initiated
   - ✅ Ringing  
   - ✅ Answered
   - ✅ Completed
6. Save

### 3. Update System Prompt (Already Done ✅)

Your agent already has the IVR detection prompt. Make sure it includes:
- Silent listening phase
- IVR trigger detection
- Tool calling logic

---

## 🧪 Testing

### Test 1: Health Check

```bash
curl https://your-webhook-url.com/health
```

Expected response:
```json
{
  "status": "ok",
  "twilio_configured": true,
  "active_calls_count": 0
}
```

### Test 2: Send DTMF (Manual)

```bash
curl -X POST https://your-webhook-url.com/send-dtmf \
  -H "Content-Type: application/json" \
  -d '{"digits": "1", "call_sid": "CA1234567890abcdef"}'
```

### Test 3: Full End-to-End

1. Make a test call using your ElevenLabs agent
2. Call a known IVR number (like your bank's support line)
3. Watch the logs:
   - Railway: Dashboard → Deployments → View Logs
   - Local: Check terminal output
4. Verify:
   - IVR detected
   - DTMF sent
   - Navigation successful

---

## 📊 Monitoring

### Check Logs

**Railway:**
```bash
railway logs
```

**Local:**
- Logs appear in terminal
- All requests are logged with timestamps

### Check Active Calls

```bash
curl https://your-webhook-url.com/active-calls
```

---

## ❗ Troubleshooting

### Problem: "Twilio client not initialized"
**Solution:** Check environment variables are set correctly

### Problem: "No active call found"
**Solution:** 
- Verify Twilio Status Callback is configured
- Check logs to see if call status webhooks are being received
- Or pass call_sid explicitly in requests

### Problem: DTMF not being sent
**Solution:**
- Verify call_sid is correct
- Check call is still active
- Look at Twilio call logs

### Problem: Agent doesn't call the tool
**Solution:**
- Check tool is enabled in agent
- Review system prompt
- Test with explicit IVR phrases

### Problem: Webhook returns 500 error
**Solution:**
- Check webhook logs
- Verify Twilio credentials
- Test with curl first

---

## 💰 Cost Estimate

- **Railway:** Free tier (500 hours/month) - More than enough
- **Render:** Free tier available
- **Twilio:** Standard call rates apply
- **ElevenLabs:** Based on your plan

**Total additional cost: $0/month for most use cases**

---

## 🔒 Security Best Practices

1. ✅ Always use HTTPS (Railway/Render provide this automatically)
2. ✅ Use environment variables for credentials (never hardcode)
3. ✅ Add webhook authentication (optional, for production)
4. ✅ Monitor logs for suspicious activity
5. ✅ Rotate Twilio auth tokens periodically

---

## 📈 Next Steps & Enhancements

Once basic flow works:

1. **Add IVR Preset Library:** Store common IVR navigation paths
2. **Implement Call Retry Logic:** Auto-retry failed DTMF sends
3. **Add Analytics:** Track IVR navigation success rates
4. **Create Dashboard:** Real-time call monitoring
5. **Multi-step IVR:** Handle complex multi-level IVR systems
6. **Database Storage:** Replace in-memory storage with Redis/PostgreSQL

---

## 📚 File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application with all endpoints |
| `requirements.txt` | Python package dependencies |
| `.env.example` | Template for environment variables |
| `Procfile` | Deployment configuration for Railway/Heroku |
| `README.md` | Project documentation |
| `DEPLOYMENT.md` | Detailed deployment instructions |
| `test_webhook.py` | Local testing script |

---

## 🎯 Success Checklist

Before going live, verify:

- [ ] Webhook deployed and health check returns 200
- [ ] Twilio credentials configured correctly
- [ ] ElevenLabs tool updated with webhook URL
- [ ] Twilio Status Callback configured
- [ ] System prompt includes IVR detection logic
- [ ] Test call successfully navigates IVR
- [ ] Logs show proper request/response flow

---

## 🆘 Support

If you encounter issues:

1. Check logs first (Railway dashboard or terminal)
2. Test each component independently (health, Twilio API, ElevenLabs tool)
3. Verify all configuration steps completed
4. Use test_webhook.py for local debugging

---

## 📝 Summary

**What you have:**
- ✅ Complete Flask webhook application
- ✅ Ready-to-deploy code
- ✅ Testing scripts
- ✅ Deployment guides for multiple platforms

**What to do next:**
1. Deploy to Railway (recommended) or run locally with ngrok
2. Configure ElevenLabs tool with webhook URL
3. Configure Twilio Status Callback
4. Test with real IVR call

**Time to production: ~10-15 minutes**

Good luck! 🚀
