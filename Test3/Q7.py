def read_blocklist(path):
	ips = set()
	with open(path, encoding="utf-8") as f:
		for line in f:
			line = line.strip()
			if line and not line.startswith("#"):
				ips.add(line)
	return ips

print(read_blocklist("blocklist.txt"))

"""
{'185.220.101.4', '203.0.113.45', '192.0.2.99', '198.51.100.7'}
"""
