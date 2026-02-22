from faker import Faker

fake = Faker()

# Generate a fake person
print("=== Fake Person ===")
print("Name:    ", fake.name())
print("Email:   ", fake.email())
print("Phone:   ", fake.phone_number())
print("Address: ", fake.address())

# Generate fake company info
print("\n=== Fake Company ===")
print("Company: ", fake.company())
print("Job:     ", fake.job())
print("Website: ", fake.url())

# Generate fake internet data
print("\n=== Fake Internet Data ===")
print("Username:", fake.user_name())
print("Password:", fake.password())
print("IPv4:    ", fake.ipv4())

# Generate a list of 5 fake users (useful for testing databases)
print("\n=== 5 Fake Users ===")
for i in range(5):
    print(f"{i+1}. {fake.name()} | {fake.email()} | {fake.city()}")
