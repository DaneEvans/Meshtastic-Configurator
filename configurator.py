import meshtastic
import meshtastic.serial_interface
from meshtastic.util import message_to_json
from importlib.metadata import version
from time import sleep


class Configurator:
    """Wrapper around a meshtastic SerialInterface exposing
    the same functionality as the previous free functions but
    as instance methods. Methods accept an optional `interface`
    argument to maintain the original function interface.
    """

    def __init__(self, devPath: str | None = None):
        self.devPath = devPath
        self.interface = None
        
    def __enter__(self):
        self.open()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
        return False

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass

    def open(self, devPath: str | None = None):
        """Open the meshtastic interface. If `devPath` is provided
        it will be used instead of the value passed to the constructor.
        Returns the created `SerialInterface` instance.
        """
        if devPath:
            self.devPath = devPath
        if self.interface is None:
            if self.devPath:
                self.interface = meshtastic.serial_interface.SerialInterface(devPath=self.devPath)
            else:
                self.interface = meshtastic.serial_interface.SerialInterface()
        return self.interface

    def close(self):
        """Close and clear the held interface if open."""
        if self.interface is not None:
            try:
                self.interface.close()
            except Exception:
                pass
            self.interface = None

    def get_interface(self):
        """Return the currently held interface, opening it if not already open."""
        if self.interface is None:
            return self.open()
        return self.interface

    def print_version(self):
        v = version("meshtastic")
        print(f'meshtastic version: {v}')
        return v

    def get_names(self):
        """Return (longName, shortName). Uses provided `interface`
        or the instance `self.interface` if none is provided.
        """
        iface = self.get_interface()
        info = iface.getMyNodeInfo()
        longName = info['user']['longName']
        shortName = info['user']['shortName']
        print(f'longName: {longName}, shortName: {shortName}')
        return longName, shortName

    def set_names(self, longName, shortName):
        """Set the owner names and verify they were applied."""
        iface = self.get_interface()
        iface.localNode.setOwner(longName, shortName)
        print(f'longName set to: {longName}, shortName set to: {shortName}')
        self.close()
        result_longName, result_shortName = self.get_names()
        print(f'Verifying names... Expected longName: {longName}, got: {result_longName}')
        print(f'Verifying names... Expected shortName: {shortName}, got: {result_shortName}')
        assert result_longName == longName, f'Expected longName: {longName}, but got: {result_longName}'
        assert result_shortName == shortName, f'Expected shortName: {shortName}, but got: {result_shortName}'
        print('Names set and verified successfully.')
        return True

    def get_radioConfig(self):
        """Return the current node configuration.
        
        This is the device and radioConfig.
        But not modules, or user.zx
         """
        iface = self.get_interface()
        config = iface.localNode.localConfig
        print(f'Current node configuration: {config}')
        return config

    # def set_radioConfig(self, config):
    #     """Set the current node configuration."""
    #     iface = self.get_interface()
    #     iface.localNode.setRadioConfig(config)
    #     print(f'Radio configuration set to: {config}')
    #     self.close()
    #     result_config = self.get_radioConfig()
    #     print(f'Verifying radio configuration... Expected: {config}, got: {result_config}')
    #     assert result_config == config, f'Expected radio configuration: {config}, but got: {result_config}'
    #     print('Radio configuration set and verified successfully.')
    #     return True

    def get_moduleConfig(self):
        """Return the current node modules configuration."""
        iface = self.get_interface()
        modules = iface.localNode.moduleConfig
        print(f'Current node modules: {modules}')
        return modules

    def get_Metadata(self):
        """Return the current node metadata configuration.

            Firmware version, device state version.
        """
        iface = self.get_interface()
        metadata = iface.localNode.getMetadata
        print(f'Current node metadata: {metadata}')
        return metadata

    def get_nodeInfo(self):
        """Return (longName, shortName). Uses provided `interface`
        or the instance `self.interface` if none is provided.
        """
        iface = self.get_interface()
        info = iface.getMyNodeInfo()
        print(f'Current node info: {info}')
        return info

    def get_pioEnv(self):
        """Return the current node pioEnv configuration."""
        iface = self.get_interface()
        pioEnv = message_to_json(iface.myInfo).get('pioEnv', None)
        print(f'Current node pioEnv: {pioEnv}')
        return pioEnv

    def get_meshtasticInfo(self):
        """Return the current node meshtasticInfo configuration."""
        iface = self.get_interface()
        meshtasticInfo = iface.showInfo() # this seems to be the whole meshtastic info, and doubled ... 
        print(f'Current node meshtasticInfo: {meshtasticInfo}')
        return meshtasticInfo

    def get_channels(self):
        """Return the current node channels configuration."""
        iface = self.get_interface()
        channels = iface.localNode.channels
        print(f'Current node channels: {channels}')
        return channels

    def set_channels(self, channels):
        """Set the current node channels configuration."""
        iface = self.get_interface()
        iface.localNode.setChannels(channels)
        print(f'Channels set to: {channels}')
        self.close()
        result_channels = self.get_channels()
        print(f'Verifying channels... Expected: {channels}, got: {result_channels}')
        assert result_channels == channels, f'Expected channels: {channels}, but got: {result_channels}'
        print('Channels set and verified successfully.')
        return True

    def get_config(self):
        """Return a dict of all the current node configuration."""
        config = {
            'radioConfig': self.get_radioConfig(),
            'moduleConfig': self.get_moduleConfig(),
            'metadata': self.get_Metadata(),
            'nodeInfo': self.get_nodeInfo(),
            'pioEnv': self.get_pioEnv(),
            'channels': self.get_channels(),
            'meshtasticInfo': self.get_meshtasticInfo()
        }
        print(f'Current node full configuration: {config}')
        return config

    def set_config(self, config):
        """Set the current node configuration from a dict."""
        # This is a placeholder for setting the full configuration.
        # The actual implementation would depend on the structure of the config dict
        # and how to apply it to the node.
        print(f'Setting node configuration: {config}')
        # Example: self.interface.localNode.setRadioConfig(config['radioConfig'])
        # Implement setting other parts of the config as needed.

    def save_config(self, filepath):
        """Save the current node configuration to a file."""
        config = self.get_config()
        with open(filepath, 'w') as f:
            json.dump(config, f, indent=4)
        print(f'Configuration saved to {filepath}')

    def load_config(self, filepath):
        """Load a node configuration from a file and apply it."""
        with open(filepath, 'r') as f:
            config = json.load(f)
        print(f'Configuration loaded from {filepath}: {config}')
        self.set_config(config)