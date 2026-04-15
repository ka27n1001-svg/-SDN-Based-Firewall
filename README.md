# SDN-Based Firewall using POX Controller

## Student Details
Name: Pratham P Shetty  
SRN: PES2UG24CS370  

---

## Project Overview
This project implements an SDN-based firewall using the POX controller and Mininet. The controller dynamically installs flow rules to allow or block traffic between hosts.

---

## Objectives
- Understand SDN architecture
- Implement match-action flow rules
- Control network traffic using a controller
- Demonstrate firewall behavior

---

## Technologies Used
- Mininet
- POX Controller
- Open vSwitch (OVS)
- Python

---

## Network Topology
- 1 Switch (s1)
- 3 Hosts (h1, h2, h3)

---

## Firewall Rules
- Allow: h1 ↔ h2
- Block: h1 ↔ h3
- Block: h3 ↔ h1

---

## Setup and Execution

1. Start POX Controller
cd ~/pox
./pox.py log.level --DEBUG firewall

2. Start Mininet
sudo mn --topo single,3 --controller=remote --switch ovsk,protocols=OpenFlow10

3. Test Connectivity
h1 ping h2   (Allowed)
h1 ping h3   (Blocked)

4. View Flow Table
sudo ovs-ofctl -O OpenFlow10 dump-flows s1

5. Save Flow Table (Optional)
sudo ovs-ofctl -O OpenFlow10 dump-flows s1 > flows.txt

---

## Expected Output

Allowed Traffic:
- h1 can ping h2 successfully

Blocked Traffic:
- h1 cannot ping h3 (100% packet loss)

---

## Sample Flow Table

priority=100,nw_src=10.0.0.1,nw_dst=10.0.0.3 actions=
priority=10 actions=FLOOD

---

## Key Concepts
- SDN (Software Defined Networking)
- OpenFlow protocol
- Controller-based traffic management
- Dynamic flow rule installation

---

## Conclusion
This project demonstrates how SDN enables centralized control of network traffic. The firewall successfully blocks restricted communication while allowing permitted traffic.

---

## References
- Mininet Documentation
- POX Controller Documentation
- OpenFlow Specification
