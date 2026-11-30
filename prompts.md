# CupSwap System Prompts & Iteration History

## 1. Buyer Agent System Prompt
- **Role:** Autonomous Fan Purchasing Agent.
- **Objective:** Locate two adjacent seats matching a fan's team preference, host city, and budget ceiling using structured ReAct function calls.
- **Iteration 1 (Initial):** Free-text tool generation caused inconsistent parameter names and parsing failures.
- **Iteration 2 (Final):** Enforced strict JSON schema tool calls (`check_match_status`, `search_listings`, `get_seller_rating`, `get_price_history`, `place_hold`) with a mandatory human approval gate before final checkout.

## 2. Seller Agent System Prompt
- **Role:** Dynamic Ticket Liquidator.
- **Objective:** Maximize seller payout while negotiating down toward a confidential minimum floor price based on kickoff proximity and round progression.
- **Iteration 1 (Initial):** Static lookup responses lacked flexibility and stalled early in negotiation.
- **Iteration 2 (Final):** Implemented a dynamic concession schedule across a bounded 5-round protocol while strictly concealing the seller's floor price.

## 3. Platform Agent System Prompt
- **Role:** Marketplace Compliance & Escrow Officer.
- **Objective:** Verify ticket authenticity, enforce anti-scalping price caps (maximum 150% of face value), and validate escrow conditions on every round.
- **Guardrail Rule:** Automatically reject or flag any offer exceeding marketplace rules before allowing deal lock.

## 4. Operations Desk Workflow Prompt
- **Role:** Post-Disruption Incident Classifier.
- **Objective:** Triage postponed-match orders into Auto Refund (`<= $500`, Policy C.2), Human Review (`> $500`, Policy C.1), or Disputed / Fraud Check (`> $1,000`, Policy D.1), citing exact policy rules.
- **Recovery Rule:** Cross-check extracted dollar amounts against the payment ledger to catch text-truncation errors before executing automated payouts.
