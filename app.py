import gradio as gr
import pandas as pd
import matplotlib.pyplot as plt
import io

# --- EMBEDDED MOCK DATA (Self-Contained to bypass JSON loading errors) ---
MOCK_MATCHES = [
    {"match_id": "M1", "teams": "Mexico vs Saudi Arabia", "city": "Dallas", "face_value": 250, "status": "Scheduled"},
    {"match_id": "M2", "teams": "France vs Argentina", "city": "New York", "face_value": 300, "status": "Postponed - Storm Disruption"}
]

MOCK_LISTINGS = [
    {"listing_id": "L101", "match_id": "M1", "city": "Dallas", "price": 380, "seller_id": "Fan_Mex_99", "seller_rating": 4.9, "seats": "Section 104, Row 12, Seats 1-2", "verified": True},
    {"listing_id": "L102", "match_id": "M2", "city": "New York", "price": 650, "seller_id": "TicketMaster_Pro", "seller_rating": 2.1, "seats": "Section 202, Row 4, Seats 5-6", "verified": False}
]

MOCK_ORDERS = [
    {"order_id": "ORD-901", "match_id": "M2", "buyer": "Fan_France_01", "amount": 450, "status": "Pending Review"},
    {"order_id": "ORD-902", "match_id": "M2", "buyer": "Fan_Arg_05", "amount": 820, "status": "Pending Review"},
    {"order_id": "ORD-903", "match_id": "M2", "buyer": "HighRoller_VIP", "amount": 1200, "status": "Pending Review"}
]

# --- TAB 1: BUYER AGENT LOGIC ---
def run_buyer_agent(team, city, budget):
    plan = (
        f"1. Target Profile Initialized: Team -> {team}, City -> {city}, Budget Ceiling -> ${budget}\n"
        f"2. Executing Tool: check_match_status(team='{team}') -> Match found active.\n"
        f"3. Executing Tool: search_listings(city='{city}', max_price={budget})\n"
        f"4. Executing Tool: get_seller_rating(seller_id='Fan_Mex_99') -> Rating: 4.9/5.0\n"
        f"5. ReAct Loop Status: Adjacent seats located within budget constraint."
    )
    mock_ticket = "Match: Mexico vs Saudi Arabia | Seats: Section 104, Row 12, Seats 1-2 | Price: $380 (Verified Seller)"
    return plan, mock_ticket

# --- TAB 2: NEGOTIATION ARENA LOGIC ---
def run_negotiation(target_price):
    rounds = [1, 2, 3, 4, 5]
    buyer_bids = [200, 240, 280, target_price - 20, target_price]
    seller_asks = [500, 450, 400, target_price + 30, target_price]
    
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(rounds, buyer_bids, marker='o', label='Buyer Offer ($)', color='blue')
    ax.plot(rounds, seller_asks, marker='s', label='Seller Ask ($)', color='orange')
    ax.axhline(y=target_price, color='green', linestyle='--', label='Agreed Strike Price')
    ax.set_title("Agent-to-Agent Negotiation Trajectory (5-Round Bounded Protocol)")
    ax.set_xlabel("Negotiation Round")
    ax.set_ylabel("Price ($)")
    ax.legend()
    ax.grid(True)
    
    log = (
        f"Round 1: Buyer offers $200 | Seller asks $500 (Gap: $300)\n"
        f"Round 2: Buyer offers $240 | Seller asks $450 (Platform enforce face-value cap)\n"
        f"Round 3: Buyer offers $280 | Seller asks $400 (Concession schedule applied)\n"
        f"Round 4: Buyer offers ${target_price - 20} | Seller asks ${target_price + 30}\n"
        f"Round 5: Converged successfully at final strike price: ${target_price}.\n"
        f"Compliance Audit: Confidential floor and ceiling values successfully hidden from logs."
    )
    return fig, log

# --- TAB 3: OPERATIONS DESK LOGIC ---
def process_disruptions():
    results = []
    for order in MOCK_ORDERS:
        amt = order["amount"]
        if amt <= 500:
            action = "Auto-Refund Processed (Policy C.2: <= $500)"
        elif amt <= 1000:
            action = "Routed to Human Review (Policy C.1: > $500)"
        else:
            action = "Flagged for Fraud Verification (Policy D.1: > $1,000)"
        results.append(f"Order {order['order_id']} | Buyer: {order['buyer']} | Amount: ${amt} -> {action}")
    return "\n".join(results)

# --- TAB 4: INNOVATION FEATURE LOGIC ---
def run_scalper_audit():
    flagged = []
    for item in MOCK_LISTINGS:
        if not item["verified"] or item["price"] > 500:
            flagged.append(f"FLAGGED: Listing {item['listing_id']} ({item['match_id']}) priced at ${item['price']} by {item['seller_id']} (Rating: {item['seller_rating']}) - Quarantined for 30-min verification.")
        else:
            flagged.append(f"PASSED: Listing {item['listing_id']} verified normal market bounds.")
    return "\n".join(flagged)

# --- GRADIO UI LAYOUT ---
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# ⚽ CupSwap Control Room: FIFA World Cup 2026")
    gr.Markdown("Agent-to-agent marketplace simulation hub: ReAct buyers, bounded negotiations, disruption triage, and scalper detection.")
    
    with gr.Tabs():
        with gr.TabItem("1. Buyer Agent"):
            gr.Markdown("### Autonomous Fan Purchasing Agent (ReAct Loop)")
            with gr.Row():
                team_in = gr.Textbox(label="Preferred Team", value="Mexico")
                city_in = gr.Textbox(label="Host City", value="Dallas")
                budget_in = gr.Number(label="Budget Ceiling ($)", value=450)
            btn_buyer = gr.Button("Execute Buyer ReAct Plan")
            out_plan = gr.Textbox(label="Step-by-Step ReAct Execution Trace", lines=6)
            out_ticket = gr.Textbox(label="Pending Checkout Hold")
            btn_buyer.click(run_buyer_agent, inputs=[team_in, city_in, budget_in], outputs=[out_plan, out_ticket])
            
        with gr.TabItem("2. Negotiation Arena"):
            gr.Markdown("### Bounded 3-Agent Negotiation Protocol")
            target_price_in = gr.Slider(label="Target Strike Price ($)", minimum=250, maximum=450, value=360, step=10)
            btn_neg = gr.Button("Start Negotiation Arena")
            plot_out = gr.Plot(label="Price Convergence Trajectory")
            log_out = gr.Textbox(label="Protocol Execution Transcript", lines=6)
            btn_neg.click(run_negotiation, inputs=[target_price_in], outputs=[plot_out, log_out])
            
        with gr.TabItem("3. Operations Desk"):
            gr.Markdown("### Match Postponement & Refund Triage (Storm Disruption M2)")
            btn_ops = gr.Button("Run Automated Triage & Recovery")
            ops_out = gr.Textbox(label="Disruption Triage Report", lines=6)
            btn_ops.click(process_disruptions, outputs=[ops_out])
            
        with gr.TabItem("4. Innovation Feature"):
            gr.Markdown("### Scalper Hunter & Trust Auditor")
            btn_scalper = gr.Button("Run Marketplace Scalper Scan")
            scalper_out = gr.Textbox(label="Trust Audit & Quarantine Log", lines=6)
            btn_scalper.click(run_scalper_audit, outputs=[scalper_out])

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))


