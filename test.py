import meshtastic
import meshtastic.serial_interface
from importlib.metadata import version
from time import sleep
from meshtastic.util import message_to_json

interface = meshtastic.serial_interface.SerialInterface()

ourNode = interface.getNode('^local')

interface.getMyNodeInfo()

