from configurator import Configurator


cfg = Configurator()
cfg.open()

ourNode = cfg.interface.getNode('^local')
print(f'Our node preferences:{ourNode.localConfig}')

cfg.interface.getMyNodeInfo()

print("testing...")
print(cfg.print_version())
print(cfg.get_names())
cfg.set_names("Logger 588A", "LOG")
print(cfg.get_names())

# Close the interface when done
cfg.close()