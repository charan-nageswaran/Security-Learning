#!/usr/bin/env python

import subprocess
import optparse
from sys import intern


#parser function
def get_arguments():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface_name", help="Enter the Interface Name to change MAC address")
    parser.add_option("-m", "--mac", dest="new_mac_address", help="Enter the new MAC Address")
    (options, arguments)= parser.parse_args()

    #code to handle errors:
    if not options.interface_name:
        parser.error("[-] Please specify the interface name, use --help for more info")
    elif not options.new_mac_address:
        parser.error("[-] Please specify a new MAC address, use --help for more info")
    return options

#MAC address change code
def mac_change(interface_name, new_mac_address):
    print("[+]Changing MAC Address for " + interface_name + " to " + new_mac_address)
    subprocess.call(["ifconfig", interface_name, "down"])
    subprocess.call(["ifconfig", interface_name, "hw", "ether", new_mac_address])
    subprocess.call(["ifconfig", interface_name, "up"])
    subprocess.call(["ifconfig", interface_name])

#function call
options = get_arguments()
mac_change(options.interface_name,options.new_mac_address)



"""
#code without function but with parser

print("[+]Changing MAC Address for "+interface_name+" to "+new_mac_address)

interface_name = options.interface_name
new_mac_address = options.new_mac_address

subprocess.call("ifconfig "+interface_name+" down", shell=True)
subprocess.call("ifconfig "+interface_name+" hw ether "+new_mac_address, shell=True)
subprocess.call("ifconfig "+interface_name+" up", shell=True)
subprocess.call("ifconfig", shell=True)
"""
"""
#secure version of the above code, since the user cannot perform any excess commands using the below code

subprocess.call(["ifconfig", interface_name, "down"])
subprocess.call(["ifconfig", interface_name, "hw", "ether", new_mac_address])
subprocess.call(["ifconfig", interface_name, "up"])
subprocess.call(["ifconfig",interface_name])
"""
