import requests


def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def tampilkan_profil(data):
    print("\n=== Profil GitHub ===")
    print(f"Username       : {data.get('login')}")
    print(f"Nama           : {data.get('name') or '-'}")
    print(f"Public Repos   : {data.get('public_repos')}")
    print(f"Followers      : {data.get('followers')}")
    print(f"Following      : {data.get('following')}")
    print(f"Tanggal Dibuat : {data.get('created_at')}")


if __name__ == "__main__":
    username = input("Masukkan username GitHub: ").strip()
    data_user = ambil_user(username)

    if data_user is None:
        print(f"Error: User '{username}' tidak ditemukan.")
    else:
        tampilkan_profil(data_user)
        daftar_repo = ambil_repo(username)

        print("\n=== 5 Repository Pertama ===")
        if daftar_repo:
            for i, repo in enumerate(daftar_repo[:5], start=1):
                bahasa = repo.get("language") or "Tidak terdeteksi"
                print(f"{i}. {repo.get('name')} ({bahasa})")
        else:
            print("Tidak ada repository publik atau gagal mengambil data.")