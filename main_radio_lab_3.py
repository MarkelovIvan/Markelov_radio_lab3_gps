import requests
import json

url = "https://httpbin.org/post"
filename = "gps_log.txt"


def run_lab_3():
    print(f"lab 3")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            print(f"Прочитано рядків з файлу: {len(lines)}")

        telemetry_data = []
        for line in lines:
            parts = line.strip().split(", ")
            entry = {
                "timestamp": parts[0],
                "lat": parts[1].replace("Lat: ", ""),
                "lon": parts[2].replace("Lon: ", ""),
                "speed": parts[3],
                "course": parts[4]
            }
            telemetry_data.append(entry)

        print("Структуровані дані (JSON):")
        print(json.dumps(telemetry_data, indent=4, ensure_ascii=False))

        print(f"\nВідправка файлу {filename} на сервер...")

        with open(filename, "rb") as f:
            files = {'file': (filename, f, 'text/plain')}
            response = requests.post(url, files=files)

        if response.status_code == 200:
            result = response.json()
            print("\n--- Відповідь сервера httpbin.org ---")

            if result.get("files"):
                print("Успіх! Файл отримано сервером у полі 'files'.")
                print(f"Вміст отриманого файлу через API:\n{result['files']['file']}")
            else:
                print("Помилка: файл не знайдено у відповіді сервера.")
        else:
            print(f"Помилка з'єднання: {response.status_code}")

    except FileNotFoundError:
        print(f"Помилка: Файл {filename} не знайдено!")


if __name__ == "__main__":
    run_lab_3()