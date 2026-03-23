import requests
import random

def fetch_customer_profile(customer_account_number):
    response = requests.get(
        f'https://takehome-desktop.d.tekvisionflow.com/sampleprofile/{customer_account_number}.json'
    )

    assert 200 <= response.status_code < 300, f'Fetch customer profile API request failed: {response.status_code}'
    return response.json()

def create_interaction_information(
    interaction_id='CHAT-10001', 
    channel='Chat',
    authentication_status='Authenticated',
    customer_account_number='10012',
    journey_name='Billing Support',
    queue_name='Billing Tier 1',
    agent_desktop_status='Connected',
    start_time='2026-03-11T10:30:00Z',
):
    return {
        'interactionId': interaction_id,
        'channel': channel,
        'authenticationStatus': authentication_status,
        'customerAccountNumber': customer_account_number,
        'journeyName': journey_name,
        'queueName': queue_name,
        'agentDesktopStatus': agent_desktop_status,
        'startTime': start_time
    }

def create_transcript(length=3):
    transcript = []
    senders = ['Customer', 'Bot', 'System']

    for i in range(length):
        sender = senders[i % 3]
        hour = (i // 3600) % 24
        minute = (i % 3600) // 60
        second = i % 60

        timestamp = f'{hour:02d}:{minute:02d}:{second:02d}'
        transcript.append({
            'sender': sender,
            'timestamp': timestamp,
            'message': f'{i}'
        })

    return transcript

def create_testrun(
        interaction_information,
        transcript
    ):
    payload = {
        'interactionInformation': interaction_information,
        'chatTranscript': transcript
    }

    response = requests.post(
        'https://takehome-desktop.d.tekvisionflow.com/api/testrun', 
        json=payload
    )

    assert 200 <= response.status_code < 300, f'Create testrun API request failed: {response.status_code}'
    return response.json()
        