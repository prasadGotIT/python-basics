environment = "Development"
is_enabled = False

if environment == "production":
    is_enabled = True
    print("Environment is production, change ticket provided.")
elif environment == "staging":
    is_enabled = True
    print("Environment is staging, change ticket provided.")
else:
    print("Environment is not production, change ticket not required.")