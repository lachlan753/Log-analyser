THRESHOLD = 3
counts = {

}
with open("authenticator.log") as f:
    for line in f:
        if "Failed password" in line:
            ip = line.split()[10]
            if ip in counts:
                counts[ip] += 1
            else:
                counts[ip] = 1


for ip, count in counts.items():
    if count >= THRESHOLD:
        print (f"[ALERT] Possible brute force from {ip} ({count} failed attempts)")