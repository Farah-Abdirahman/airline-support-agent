# Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           AIRLINE CUSTOMER SUPPORT AGENT                        │
│                              AWS Bedrock AgentCore                              │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌──────────────────────────────────────────────────────────┐
│   Streamlit     │    │                    Agent Runtime                         │
│   Frontend      │◄──►│  ┌─────────────────┐  ┌─────────────────────────────────┐ │
│                 │    │  │  Bedrock Agent  │  │       Memory Management         │ │
│ • Natural Lang  │    │  │                 │  │                                 │ │
│ • Quick Actions │    │  │ • Claude Model  │  │ • Conversation History          │ │
│ • Rebooking UI  │    │  │ • Tool Selection│  │ • Customer Preferences          │ │
│ • Progress Bars │    │  │ • Decision Logic│  │ • Session Context               │ │
└─────────────────┘    │  └─────────────────┘  └─────────────────────────────────┘ │
                       └──────────────────────────────────────────────────────────┘
                                              │
                                              ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              AIRLINE TOOLS LAYER                                │
├─────────────────┬─────────────────┬─────────────────┬─────────────────────────┤
│ Flight Status   │ Booking Lookup  │ Refund Process  │ Rebooking Agent         │
│                 │                 │                 │                         │
│ • Real-time     │ • Multi-param   │ • Eligibility   │ • Step-by-step flow     │
│   monitoring    │   search        │   check         │ • Alternative search    │
│ • Disruption    │ • Customer      │ • Automated     │ • Intelligent matching  │
│   analysis      │   verification  │   processing    │ • Progress tracking     │
└─────────────────┴─────────────────┴─────────────────┴─────────────────────────┘
                                              │
                                              ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            AWS LAMBDA FUNCTIONS                                 │
├─────────────────┬─────────────────┬─────────────────┬─────────────────────────┤
│check_flight_    │lookup_booking() │process_refund() │process_rebooking()      │
│status()         │                 │                 │                         │
│                 │                 │                 │process_claim()          │
└─────────────────┴─────────────────┴─────────────────┴─────────────────────────┘
                                              │
                                              ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              DATA LAYER                                        │
├─────────────────┬─────────────────┬─────────────────┬─────────────────────────┤
│   DynamoDB      │   DynamoDB      │   DynamoDB      │      SSM Parameters     │
│ Flight Table    │ Booking Table   │  Claims Table   │                         │
│                 │                 │                 │ • Table Names           │
│ • Flight Info   │ • Reservations  │ • Compensation  │ • Configuration         │
│ • Status        │ • Customer Data │ • Processing    │ • Environment Settings  │
│ • Disruptions   │ • Eligibility   │ • Tracking      │                         │
└─────────────────┴─────────────────┴─────────────────┴─────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────┐
│                           AUTHENTICATION & SECURITY                            │
├─────────────────┬─────────────────┬─────────────────┬─────────────────────────┤
│   Cognito       │  API Gateway    │   IAM Roles     │    Session Management   │
│                 │                 │                 │                         │
│ • User Auth     │ • Rate Limiting │ • Permissions   │ • State Persistence     │
│ • Session Mgmt  │ • Request       │ • Resource      │ • Context Tracking      │
│ • Token Mgmt    │   Validation    │   Access        │                         │
└─────────────────┴─────────────────┴─────────────────┴─────────────────────────┘

                                    DATA FLOW
                                    ─────────

1. Customer Request → Streamlit Frontend
2. Frontend → Bedrock Agent Runtime
3. Agent analyzes request using Claude model
4. Agent selects appropriate tools based on intent
5. Tools execute via Lambda functions
6. Lambda functions query/update DynamoDB tables
7. Results flow back through agent to frontend
8. Agent provides intelligent response with next steps

                                 AGENTIC BEHAVIORS
                                 ─────────────────

• Autonomous tool selection based on natural language
• Multi-step workflow orchestration (rebooking process)
• Context-aware decision making
• Memory-driven personalization
• Proactive error handling and recovery
• Real-time progress communication
```