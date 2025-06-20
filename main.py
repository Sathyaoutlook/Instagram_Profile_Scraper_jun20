import instaloader

def fetch_instagram_profile(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        print(f"\n📄 Profile Info for @{username}")
        print(f"Full Name: {profile.full_name}")
        print(f"Bio: {profile.biography}")
        print(f"Followers: {profile.followers}")
        print(f"Following: {profile.followees}")
        print(f"Profile Pic URL: {profile.profile_pic_url}")
    except Exception as e:
        print("❌ Error:", e)

def main():
    username = input("Enter Instagram username: ")
    fetch_instagram_profile(username)

if __name__ == "__main__":
    main()
