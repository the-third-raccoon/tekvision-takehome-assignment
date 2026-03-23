from api.api_requests import create_testrun, create_interaction_information, create_transcript, fetch_customer_profile
from ui_interaction.ui_interaction import UIInteraction
from ui_interaction.pages.agent_desktop_page import AgentDesktopPage
import pytest
from utils.constants import AgentStatus, WorkspaceTab
from selenium.webdriver.common.keys import Keys
from utils.assertions import assert_by_value
import time

def test_agent_statuses(webdriver, subtests):
    interaction_information = create_interaction_information()
    transcript = create_transcript()
    testrun_data = create_testrun(interaction_information, transcript)
    
    webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
    customer_profile = fetch_customer_profile(10001)

    agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))

    # Check initialization
    with subtests.test(msg='Initial status'):
        agent_desktop_page.validate(
            is_chat_accepted=False,
            agent_status=agent_desktop_page.top_bar.get_agent_status(),
            workspace_tab=None,
            interaction_information=interaction_information,
            transcript=transcript,
            customer_profile=customer_profile
        )
    
    # Check all agent status transitions
    for from_agent_status in AgentStatus:
        for to_agent_status in AgentStatus:
            with subtests.test(msg=f'Status transition: {from_agent_status.value} -> {to_agent_status.value}'):
                agent_desktop_page.top_bar.set_agent_status(from_agent_status.value)
                agent_desktop_page.top_bar.set_agent_status(to_agent_status.value)
                agent_desktop_page.validate(
                    is_chat_accepted=False,
                    agent_status=to_agent_status.value,
                    workspace_tab=None,
                    interaction_information=interaction_information,
                    transcript=transcript,
                    customer_profile=customer_profile
                )

def test_initial_chat_size(webdriver, subtests):
    interaction_information = create_interaction_information()
    
    sizes = [1, 10, 25, 50, 100, 250]
    for i in sizes:
        transcript = create_transcript(i)
        testrun_data = create_testrun(interaction_information, transcript)
        
        webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
        customer_profile = None

        agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
        agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
        agent_desktop_page.chat_panel.accept_chat_invite_button.click()
        with subtests.test(msg=f'Chat size: {i}'):
            agent_desktop_page.validate(
                is_chat_accepted=True,
                agent_status=AgentStatus.READY.value,
                workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
                interaction_information=interaction_information,
                transcript=transcript,
                customer_profile=customer_profile
            )

def test_switch_tabs(webdriver, subtests):
    customer_account_number = '10001'
    interaction_information = create_interaction_information(customer_account_number=customer_account_number)
    transcript = create_transcript()
    testrun_data = create_testrun(interaction_information, transcript)
    
    webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
    customer_profile = fetch_customer_profile(customer_account_number)

    agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
    agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
    agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
    agent_desktop_page.chat_panel.accept_chat_invite_button.click()
    
    for from_agent_status in AgentStatus:
        for to_agent_status in AgentStatus:
            with subtests.test(msg=f'Tab switch status transition: {from_agent_status.value} -> {to_agent_status.value}'):
                agent_desktop_page.top_bar.set_agent_status(from_agent_status.value)
                agent_desktop_page.top_bar.set_agent_status(to_agent_status.value)
                for i in range(3):
                    # Switch to customer profile
                    agent_desktop_page.workspace.customer_profile_button.click()
                    agent_desktop_page.validate(
                        is_chat_accepted=True,
                        agent_status=to_agent_status.value,
                        workspace_tab=WorkspaceTab.CUSTOMER_PROFILE,
                        interaction_information=interaction_information,
                        transcript=transcript,
                        customer_profile=customer_profile
                    )
                    # Switch to interaction information
                    agent_desktop_page.workspace.interaction_information_button.click()
                    agent_desktop_page.validate(
                        is_chat_accepted=True,
                        agent_status=to_agent_status.value,
                        workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
                        interaction_information=interaction_information,
                        transcript=transcript,
                        customer_profile=customer_profile
                    )

def test_authenticated_profiles(webdriver, subtests):
    interaction_information = create_interaction_information()
    transcript = create_transcript()

    for i in range(10001, 10051):
        with subtests.test(msg=f'Profile: {i}'):
            interaction_information['customerAccountNumber'] = str(i)
            testrun_data = create_testrun(interaction_information, transcript)
            webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
            customer_profile = fetch_customer_profile(i)

            agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
            agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
            agent_desktop_page.chat_panel.accept_chat_invite_button.click()

            validate_profiles_helper(agent_desktop_page, interaction_information, transcript, customer_profile)

def test_unauthenticated_profiles(webdriver, subtests):
    interaction_information = create_interaction_information()
    interaction_information['authenticationStatus'] = 'Not Authenticated'
    transcript = create_transcript()

    interaction_information['customerAccountNumber'] = ''
    for i in range(10001, 10052):
        with subtests.test(msg=f"Profile: {interaction_information['customerAccountNumber']}"):
            testrun_data = create_testrun(interaction_information, transcript)
            webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
            customer_profile = None

            agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
            agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
            agent_desktop_page.chat_panel.accept_chat_invite_button.click()

            validate_profiles_helper(agent_desktop_page, interaction_information, transcript, customer_profile)
            interaction_information['customerAccountNumber'] = str(i)

def test_chat_size(webdriver, subtests):
    interaction_information = create_interaction_information()
    transcript = create_transcript(1)
    testrun_data = create_testrun(interaction_information, transcript)
    webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
    customer_profile = None

    agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
    agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
    agent_desktop_page.chat_panel.accept_chat_invite_button.click()

    for i in range(25):
        with subtests.test(msg=f"Message: {i}"):
            assert_by_value(agent_desktop_page.chat_panel.chat_stream.send_button.is_disabled(), True, 'Send button', 'Is disabled.')
            message = f'Sent {i}'
            agent_desktop_page.chat_panel.chat_stream.type_keys(message)
            transcript.append({
                'sender': 'Agent',
                'timestamp': None,
                'message': message
            })
            transcript.append({
                'sender': 'Customer',
                'timestamp': None,
                'message': f'this is customer msg, I got your msg [{message}]'
            })
            assert_by_value(agent_desktop_page.chat_panel.chat_stream.send_button.is_disabled(), False, 'Send button', 'Is disabled.')
            # Test submit with ENTER
            if i % 2 == 0:
                agent_desktop_page.chat_panel.chat_stream.type_keys(Keys.ENTER)
            # Test submit with SEND
            else:
                agent_desktop_page.chat_panel.chat_stream.send_button.click()
            
            agent_desktop_page.validate(
                is_chat_accepted=True,
                agent_status=AgentStatus.READY.value,
                workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
                interaction_information=interaction_information,
                transcript=transcript,
                customer_profile=customer_profile
            )

def test_chat_special_text(webdriver, subtests):
    interaction_information = create_interaction_information()
    transcript = create_transcript(1)
    testrun_data = create_testrun(interaction_information, transcript)
    webdriver.get(f"https://takehome-desktop.d.tekvisionflow.com/desktop/{testrun_data['runId']}")
    customer_profile = None

    agent_desktop_page = AgentDesktopPage(UIInteraction(webdriver))
    agent_desktop_page.top_bar.set_agent_status(AgentStatus.READY.value)
    agent_desktop_page.chat_panel.accept_chat_invite_button.click()

    messages = [
        'The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog', # Long
        'ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ', # Long no spaces
        '1', # Short
        '!@#$%^&*()' # Special
    ]
    for i, message in enumerate(messages):
        with subtests.test(msg=f"Message: {message}"):
            agent_desktop_page.chat_panel.chat_stream.type_keys(message)
            transcript.append({
                'sender': 'Agent',
                'timestamp': None,
                'message': message
            })
            transcript.append({
                'sender': 'Customer',
                'timestamp': None,
                'message': f'this is customer msg, I got your msg [{message}]'
            })
            agent_desktop_page.chat_panel.chat_stream.type_keys(Keys.ENTER)
            agent_desktop_page.validate(
                is_chat_accepted=True,
                agent_status=AgentStatus.READY.value,
                workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
                interaction_information=interaction_information,
                transcript=transcript,
                customer_profile=customer_profile
            )

def validate_profiles_helper(agent_desktop_page, interaction_information, transcript, customer_profile):
    # Check initial interaction information
    agent_desktop_page.validate(
        is_chat_accepted=True,
        agent_status=AgentStatus.READY.value,
        workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
        interaction_information=interaction_information,
        transcript=transcript,
        customer_profile=customer_profile
    )
    # Switch to customer profile
    agent_desktop_page.workspace.customer_profile_button.click()
    agent_desktop_page.validate(
        is_chat_accepted=True,
        agent_status=AgentStatus.READY.value,
        workspace_tab=WorkspaceTab.CUSTOMER_PROFILE,
        interaction_information=interaction_information,
        transcript=transcript,
        customer_profile=customer_profile
    )
    # Switch to interaction information
    agent_desktop_page.workspace.interaction_information_button.click()
    agent_desktop_page.validate(
        is_chat_accepted=True,
        agent_status=AgentStatus.READY.value,
        workspace_tab=WorkspaceTab.INTERACTION_INFORMATION,
        interaction_information=interaction_information,
        transcript=transcript,
        customer_profile=customer_profile
    )