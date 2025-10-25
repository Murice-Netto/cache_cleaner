import getpass
import os

USER_NAME: str = getpass.getuser()


def show_options():
    print("< Select what cache to clear >\n")
    print("1. VsCode")
    print("2. Windows\n")


def get_user_optiom() -> int:
    user_choosen_option: str = input("Option: ")
    return int(user_choosen_option)


def clear_terminal():
    windows: str = "nt"
    if os.name == windows:
        os.system("cls")
    else:
        os.system("clear")


def clear_vscode_cache():
    cache_locations: list[str] = [
        f"C:\\Users\\{USER_NAME}\\AppData\\Roaming\\Code\\CachedData",
        f"C:\\Users\\{USER_NAME}\\AppData\\Roaming\\Code\\Backups",
        f"C:\\Users\\{USER_NAME}\\AppData\\Roaming\\Code\\User\\History",
    ]
    deleted_files: int = 0
    not_deleted_files: int = 0
    for cache_path in cache_locations:
        files = os.listdir(cache_path)
        for file_name in files:
            file_path: str = os.path.join(cache_path, file_name)
            try:
                os.remove(file_path)
                deleted_files += 1
            except PermissionError:
                not_deleted_files += 1
                continue
    print(
        f"\n[ {deleted_files}/{deleted_files + not_deleted_files} files were deleted ]\n"
    )


def clear_windows_cache():
    cache_locations: list[str] = [
        f"C:\\Users\\{USER_NAME}\\AppData\\Local\\Temp",
        "C:\\Windows\\Temp",
    ]
    deleted_files: int = 0
    not_deleted_files: int = 0
    for cache_path in cache_locations:
        files = os.listdir(cache_path)
        for file_name in files:
            file_path: str = os.path.join(cache_path, file_name)
            try:
                os.remove(file_path)
                deleted_files += 1
            except PermissionError:
                not_deleted_files += 1
                continue
    print(
        f"\n[ {deleted_files}/{deleted_files + not_deleted_files} files were deleted ]\n"
    )


def main():
    try:
        clear_terminal()
        show_options()
        user_optin: int = get_user_optiom()
        match user_optin:
            case 1:
                clear_vscode_cache()
            case 2:
                clear_windows_cache()
            case _:
                raise Exception("Invalid option.")
        print("Cache clearned!")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
