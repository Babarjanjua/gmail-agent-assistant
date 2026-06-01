from tools import get_gmail_service

service = get_gmail_service()

profile = service.users().getProfile(
    userId="me"
).execute()

print("\nGmail connected successfully!")
print(profile)