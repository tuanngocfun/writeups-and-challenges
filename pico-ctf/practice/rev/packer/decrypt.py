hex_string = "7069636f4354467b5539585f556e5034636b314e365f42316e34526933535f62646438343839337d"

# Convert hex to bytes
bytes_object = bytes.fromhex(hex_string)

# Convert bytes to ASCII string
ascii_string = bytes_object.decode("utf-8")

print(ascii_string)
