from flask import Flask, request, jsonify
from twilio.rest import Client
import os
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Twilio credentials from environment variables
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')

# Initialize Twilio client
if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    logger.info("Twilio client initialized successfully")
else:
    client = None
    logger.warning("Twilio credentials not found in environment variables")

# In-memory storage for active calls (use Redis/Database in production)
active_calls = {}

@app.route('/send-dtmf', methods=['POST'])
def send_dtmf():
    """
    Endpoint to send DTMF tones to an active Twilio call.
    Expected JSON payload: {"digits": "1", "call_sid": "CAxxxx" (optional)}
    """
    try:
        data = request.json
        logger.info(f"Received DTMF request: {data}")
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No JSON payload received"
            }), 400
        
        digits = data.get('digits', '0')
        
        # Try to get call_sid from multiple sources
        call_sid = (
            data.get('call_sid') or 
            data.get('conversation_id') or
            data.get('CallSid')
        )
        
        # If no call_sid provided, try to get the most recent active call
        if not call_sid and active_calls:
            # Get the most recent call
            call_sid = list(active_calls.values())[-1]
            logger.info(f"Using most recent active call: {call_sid}")
        
        if not call_sid:
            logger.error("No call_sid found")
            return jsonify({
                "success": False,
                "error": "No active call found. call_sid is required."
            }), 400
        
        if not client:
            logger.error("Twilio client not initialized")
            return jsonify({
                "success": False,
                "error": "Twilio client not initialized. Check credentials."
            }), 500
        
        # Send DTMF tones to Twilio
        logger.info(f"Sending DTMF '{digits}' to call {call_sid}")
        
        # Update the call with new TwiML to play DTMF
        call = client.calls(call_sid).update(
            twiml=f'<Response><Play digits="{digits}"/></Response>'
        )
        
        logger.info(f"Successfully sent DTMF '{digits}' to call {call_sid}")
        
        return jsonify({
            "success": True,
            "message": f"Sent DTMF: {digits}",
            "call_sid": call_sid,
            "digits": digits,
            "timestamp": datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Error sending DTMF: {str(e)}", exc_info=True)
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/webhook/call-status', methods=['POST'])
def call_status():
    """
    Twilio status callback webhook to track active calls.
    Configure this in Twilio Console under Phone Number settings.
    """
    try:
        call_sid = request.values.get('CallSid')
        call_status = request.values.get('CallStatus')
        to_number = request.values.get('To')
        from_number = request.values.get('From')
        direction = request.values.get('Direction')
        
        logger.info(f"Call Status Update - SID: {call_sid}, Status: {call_status}, To: {to_number}, From: {from_number}, Direction: {direction}")
        
        # Store active calls
        if call_status in ['ringing', 'in-progress', 'answered']:
            active_calls[to_number] = call_sid
            logger.info(f"Added call to active calls: {to_number} -> {call_sid}")
        elif call_status in ['completed', 'busy', 'failed', 'no-answer', 'canceled']:
            # Remove from active calls
            if to_number in active_calls:
                del active_calls[to_number]
                logger.info(f"Removed call from active calls: {to_number}")
        
        return '', 200
        
    except Exception as e:
        logger.error(f"Error in call status webhook: {str(e)}", exc_info=True)
        return '', 500


@app.route('/webhook/elevenlabs', methods=['POST'])
def elevenlabs_webhook():
    """
    Optional: Webhook to receive events from ElevenLabs
    This can help track conversation IDs and map them to Twilio calls
    """
    try:
        data = request.json
        logger.info(f"Received ElevenLabs webhook: {data}")
        
        # You can implement conversation tracking logic here
        
        return jsonify({"received": True})
        
    except Exception as e:
        logger.error(f"Error in ElevenLabs webhook: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500


@app.route('/active-calls', methods=['GET'])
def get_active_calls():
    """Get list of currently active calls"""
    return jsonify({
        "active_calls": active_calls,
        "count": len(active_calls)
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "message": "ElevenLabs DTMF Webhook is running",
        "twilio_configured": client is not None,
        "active_calls_count": len(active_calls),
        "timestamp": datetime.utcnow().isoformat()
    })


@app.route('/', methods=['GET'])
def home():
    """Root endpoint with API documentation"""
    return jsonify({
        "service": "ElevenLabs DTMF Webhook for IVR Navigation",
        "version": "1.0.0",
        "endpoints": {
            "/": "GET - API documentation (this page)",
            "/health": "GET - Health check and status",
            "/send-dtmf": "POST - Send DTMF tones (payload: {\"digits\": \"1\", \"call_sid\": \"CAxxxx\"})",
            "/webhook/call-status": "POST - Twilio call status webhook",
            "/webhook/elevenlabs": "POST - ElevenLabs events webhook",
            "/active-calls": "GET - List active calls"
        },
        "status": "operational",
        "twilio_configured": client is not None
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting Flask app on port {port}, debug={debug}")
    app.run(host='0.0.0.0', port=port, debug=debug)
