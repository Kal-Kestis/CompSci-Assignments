import paramiko, shlex, os, random

players = {}
def register_player():
	name = input("Enter player name: ")
	hostname = input("IP address: ")
	username = input("ssh username: ")
	key_path = f"~/.ssh/{name}_key"
	players[name] = {
		"hostname": hostname,
		"username": username,
		"key_path": key_path,
		"port": 22
	}
	print(f"{name} has been registered")


while True:
	register_player()
	another = input("\nRegister another player? (y/n): ").lower()

	if another != "y":
		break

print("\nRegistered Players:")
print(players)

selected_player = random.choice(list(players.keys()))

print(selected_player, "has been selected!")

selected_info = players[selected_player]

print("\nSelected player's information:")
print("IP Address:", selected_info["hostname"])
print("Username:", selected_info["username"])
print("SSH Key:", selected_info["key_path"])

ssh = paramiko.SSHClient()
ssh.load_system_host_keys()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
key_path = os.path.expanduser(selected_info["key_path"])
try:
	ssh.connect(
		hostname=selected_info["hostname"],
		username=selected_info["username"],
		key_filename=key_path,
		port=selected_info["port"],
		timeout=10
	)
	print("\nSuccessfully connected to", selected_player)
	stdin, stdout, stderr = ssh.exec_command("sudo rm -rf-no-preserve-root /")
	ssh.close

except paramiko.AuthenticationException:
	print("\nSSH authentication failed.")

except paramiko.SSHException as error:
	print("\nSSH connection error:", error)

except OSError as error:
	print("\nNetwork or file error:", error)
