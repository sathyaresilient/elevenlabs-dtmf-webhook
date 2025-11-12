# Quick Deployment Guide - Railway.app

Railway is the easiest way to deploy this webhook. It takes ~5 minutes.

## Step 1: Create Railway Account

1. Go to https://railway.app
2. Click "Login" and use GitHub to sign up (free tier available)

## Step 2: Deploy from GitHub

### Option A: Deploy from this directory

1. Push this code to a GitHub repo:
```bash
cd /path/to/elevenlabs-dtmf-webhook
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main
```

2. In Railway dashboard:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway will auto-detect it's a Python app

### Option B: Deploy directly (if Railway CLI installed)

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize and deploy
railway init
railway up
```

## Step 3: Add Environment Variables

In Railway dashboard:
1. Click on your project
2. Go to "Variables" tab
3. Add these variables:
   ```
   TWILIO_ACCOUNT_SID = your_twilio_account_sid
   TWILIO_AUTH_TOKEN = your_twilio_auth_token
   ```
4. Railway will automatically redeploy

## Step 4: Get Your Public URL

1. In Railway, go to "Settings" tab
2. Click "Generate Domain"
3. You'll get a URL like: `https://your-app.railway.app`

## Step 5: Test Your Deployment

```bash
curl https://your-app.railway.app/health
```

Should return:
```json
{
  "status": "ok",
  "message": "ElevenLabs DTMF Webhook is running",
  "twilio_configured": true
}
```

## Step 6: Update ElevenLabs

1. Go to ElevenLabs → Tools → send_dtmf
2. Update webhook URL to: `https://your-app.railway.app/send-dtmf`
3. Save

## Step 7: Configure Twilio

1. Twilio Console → Phone Numbers → Your ElevenLabs Number
2. Status Callback URL: `https://your-app.railway.app/webhook/call-status`
3. Save

## Done! 🎉

Your webhook is now live and ready to handle IVR navigation.

## Troubleshooting

**Deployment failed:**
- Check Railway logs for errors
- Ensure requirements.txt is correct
- Verify Python version compatibility

**Webhook not working:**
- Check Railway logs: `railway logs`
- Verify environment variables are set
- Test with curl first

**Cost:**
- Railway free tier: 500 hours/month, $5 credit
- Should be more than enough for this use case

## Alternative: Render.com

If you prefer Render:
1. Go to https://render.com
2. New → Web Service
3. Connect GitHub repo
4. Build: `pip install -r requirements.txt`
5. Start: `gunicorn app:app`
6. Add environment variables
7. Deploy

Render also has a generous free tier!
