from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# 🔴 BLOCK RULES (h1 <-> h3)
BLOCKED = [
    ("10.0.0.1", "10.0.0.3"),
    ("10.0.0.3", "10.0.0.1")
]

def _handle_PacketIn(event):
    packet = event.parsed

    if not packet.parsed:
        log.warning("Ignoring incomplete packet")
        return

    ip_packet = packet.find('ipv4')

    if ip_packet:
        src = str(ip_packet.srcip)
        dst = str(ip_packet.dstip)

        log.info(f"Packet from {src} to {dst}")

        # 🔴 BLOCK TRAFFIC
        if (src, dst) in BLOCKED:
            log.info(f"BLOCKED: {src} -> {dst}")

            # Install DROP flow rule
            msg = of.ofp_flow_mod()
            msg.match = of.ofp_match.from_packet(packet)
            msg.priority = 100
            # No action = DROP
            event.connection.send(msg)
            return

        # 🟢 ALLOW TRAFFIC
        log.info(f"ALLOWED: {src} -> {dst}")

        msg = of.ofp_flow_mod()
        msg.match = of.ofp_match.from_packet(packet)
        msg.priority = 10
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)


def _handle_ConnectionUp(event):
    log.info("Switch connected: %s", event.connection)


def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)