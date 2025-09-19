import base64
import hashlib
import os
import uuid
import json
import jwt
from urllib.parse import urlencode
import requests
import streamlit as st
from scripts.utils import get_ssm_parameter


class AuthManager:
    def __init__(self):
        self.cognito_domain = get_ssm_parameter(
            "/app/customersupport/agentcore/cognito_domain"
        ).replace("https://", "")
        self.client_id = get_ssm_parameter(
            "/app/customersupport/agentcore/web_client_id"
        )
        self.redirect_uri = "http://localhost:8501/"
        self.scopes = "email openid profile"
        # Use session state instead of cookies for simplicity
        if 'auth_data' not in st.session_state:
            st.session_state.auth_data = {}

    def generate_pkce_pair(self):
        code_verifier = (
            base64.urlsafe_b64encode(os.urandom(40)).decode("utf-8").rstrip("=")
        )
        code_challenge = (
            base64.urlsafe_b64encode(hashlib.sha256(code_verifier.encode()).digest())
            .decode("utf-8")
            .rstrip("=")
        )
        return code_verifier, code_challenge

    def logout(self):
        # Clear session state
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.experimental_rerun()

    def handle_oauth_callback(self):
        # Simplified - skip OAuth for demo
        pass

    def get_login_url(self):
        return "#"  # Simplified for demo

    def is_authenticated(self):
        return st.session_state.auth_data.get("authenticated", False)

    def get_tokens(self):
        return {"access_token": "demo_token"}

    def get_user_claims(self):
        return {"given_name": "Demo User", "email": "demo@airline.com", "cognito:username": "demo_user"}
