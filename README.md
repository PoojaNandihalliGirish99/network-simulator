
# Network Protocol Simulator

## 🚀 AIM
✅ Add latency and packet drop simulation  
✅ Implement TCP/UDP simulation

## Retransmission
Send → track time → periodically check → resend ONLY timed-out packets

## Sliding Window (Window Size)
The sliding window mechanism controls how many packets can be sent without waiting for acknowledgments (ACKs).

ACKs dynamically free space in the window

Example

For a window size of 3:

Send:   [1] [2] [3]   (window full)
ACK 1 → remove 1
Window becomes: [2] [3] [ ]
Send:   [4]

## 🧠 Components
- Node = "I want to send data"
- Protocol = "Here’s HOW we send it"
- Network = "I’ll deliver it (maybe)"