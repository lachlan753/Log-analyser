with open("authenticator.log") as f:
    for line in f:
        if "Failed password" in line:
            ip = line.split()[10]
            print(ip)