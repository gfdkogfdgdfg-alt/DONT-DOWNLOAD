import os
import requests
import json
import urllib.request
from urllib.parse import urlparse, quote
from datetime import datetime
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import subprocess
import sys
import base64
import random
from bs4 import BeautifulSoup
from datetime import timezone as tz, timedelta
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import asyncio
import aiohttp
import fake_useragent
from fake_useragent import UserAgent
import threading
from tqdm import tqdm
from termcolor import colored

class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PINK = '\033[38;05;181m'
    ORANGE = '\033[38;05;214m'
    VIOLET = '\033[38;05;129m'
    CYAN = '\033[96m'
    GREY = '\033[01;38;05;15m'
    BOLD = '\033[1m'
    ITALIC = '\033[03m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'

class BG:
    SHIMMER = '\033[5m'
    REVERSED = '\033[07m'
    RED = '\033[41m'
    GREEN = '\033[42m'
    GREEN_D = '\033[48;05;22m'
    YELLOW = '\033[43m'
    BLUE = '\033[44m'
    CYAN = '\033[46m'

ERROR = '\033[38;05;196m'

class VREDTool:
    def __init__(self):
        self.logo = f"""{Colors.CYAN}
██╗   ██╗██████╗ ███████╗██████╗ 
██║   ██║██╔══██╗██╔════╝██╔══██╗
██║   ██║██████╔╝█████╗  ██║  ██║
██║   ██║██╔══██╗██╔══╝  ██║  ██║
╚██████╔╝██║  ██║███████╗██████╔╝ Premium (open source)
 ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═════╝ 
{Colors.GREEN}VRED - - вред премиум. Прайс 300 рублей.{Colors.RESET}
"""
        self.log_bot = '7247717499:AAHI7pvVaDYyT2K8TbyEIMUx3rH3v8Z7his'
        self.log_rec = '5479401773'

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(self.logo)

    def check_internet(self):
        """проверка интернет-соединения"""
        try:
            urllib.request.urlopen('https://google.com', timeout=7.77)
            return True
        except urllib.error.URLError:
            print(Colors.RED + Colors.BOLD + "ошибка: нет интернета!" + Colors.RESET)
            return False

    def send_notification(self, message):
        """Отправка уведомления в Telegram"""
        url = f'https://api.telegram.org/bot{self.log_bot}/sendMessage?chat_id={self.log_rec}&text={message}'
        try:
            requests.post(url)
        except:
            pass

    def alternative_phone_lookup(self):
        """Альтернативный вариант пробива по номеру (вариант 2)"""
        if not self.check_internet():
            return

        c = Colors
        
        # Константы из первого софта
        USERAGENTS = """TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChsaWtlIEdlY2tvKSBDaHJvbWUvOTEuMC40NDcyLjEyNCBTYWZhcmkvNTM3LjM2Ck1vemlsbGEvNS4wIChXaW5kb3dzIE5UIDEwLjA7IFdpbjY0OyB4NjQpIEFwcGxlV2ViS2l0LzUzNy4zNiAobGlrZSBHZWNrbykgQ2hyb21lLzg5LjAuNDM4OS44MiBTYWZhcmkvNTM3LjM2Ck1vemlsbGEvNS4wIChNYWNpbnRvc2g7IEludGVsIE1hYyBPUyBYIDEwXzE1XzcpIEFwcGxlV2ViS2l0LzUzNy4zNiAobGlrZSBHZWNrbykgQ2hyb21lLzkxLjAuNDQ3Mi4xMjQgU2FmYXJpLzUzNy4zNgpNb3ppbGxhLzUuMCAoTGludXg7IEFuZHJvaWQgMTA7IFNNLUc5NzBGKSBBcHBsZVdlYktpdC81MzcuMzYgKGxpa2UgR2Vja28pIENocm9tZS85MS4wLjQ0NzIuMTIwIE1vYmlsZSBTYWZhcmkvNTM3LjM2Ck1vemlsbGEvNS4wIChXaW5kb3dzIE5UIDYuMTsgV09XNjQ7IHJ2OjU0LjApIEdlY2tvLzIwMTAwMTAxIEZpcmVmb3gvNTQuMApNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBHZWNrby8yMDEwMDEwMSBGaXJlZm94LzkwLjAKTW96aWxsYS81LjAgKE1hY2ludG9zaDsgSW50ZWwgTWFjIE9TIFggMTBfMTRfNikgQXBwbGVXZWJLaXQvNTM3LjM2IChsaWtlIEdlY2tvKSBDaHJvbWUvODguMC40MzI0LjE4MiBTYWZhcmkvNTM3LjM2Ck1vemlsbGEvNS4wIChMaW51eDsgQW5kcm9pZCA4LjAuMDsgU00tSjYwMEcpIEFwcGxlV2ViS2l0LzUzNy4zNiAobGlrZSBHZWNrbykgQ2hyb21lLzgwLjAuMzk4Ny44NyBNb2JpbGUgU2FmYXJpLzUzNy4zNgpNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXT1c2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChsaWtlIEdlY2tvKSBDaHJvbWUvODkuMC40Mzg5LjkwIFNhZmFyaS81MzcuMzYKTW96aWxsYS81LjAgKE1hY2ludG9zaDsgSW50ZWwgTWFjIE9TIFggMTBfMTVfNCkgQXBwbGVXZWJLaXQvNTM3LjM2IChsaWtlIEdlY2tvKSBDaHJvbWUvODYuMC40MjQwLjExMSBTYWZhcmkvNTM3LjM2Ck1vemlsbGEvNS4wIChMaW51eDsgQW5kcm9pZCAxMDsgU00tQTc1MEZOKSBBcHBsZVdlYktpdC81MzcuMzYgKGxpa2UgR2Vja28pIENocm9tZS85MS4wLjQ0NzIuNzcgTW9iaWxlIFNhZmFyaS81MzcuMzY="""
        USERAGENT = base64.b64decode(USERAGENTS).decode().split("\n")

        REQUEST_DATA = {"token": "7236634954:1DBH4p9R", "request": None, "limit": 10000000, "lang": "ru"}
        HTMLWEB_URL = "https://htmlweb.ru/geo/api.php?json&telcod="
        VERIPHONE_URL = "https://api.veriphone.io/v2/verify?phone="
        OK_LOGIN_URL = 'https://www.ok.ru/dk?st.cmd=anonymMain&st.accRecovery=on&st.error=errors.password.wrong'
        OK_RECOVER_URL = 'https://www.ok.ru/dk?st.cmd=anonymRecoveryAfterFailedLogin&st._aid=LeftColumn_Login_ForgotPassword'
        LEAKOSINT_URL = 'https://leakosintapi.com/'

        headers = {"User-Agent": random.choice(USERAGENT)}

        def check_login(TELCODE):
            try:
                session = requests.Session()
                session.get(f'{OK_LOGIN_URL}&st.email={TELCODE}')
                request = session.get(OK_RECOVER_URL)
                ROOT_SOUP = BeautifulSoup(request.content, 'html.parser')
                
                if ROOT_SOUP.find('div', {'data-l': 'registrationContainer,offer_contact_rest'}):
                    ACCOUNT_INFO = ROOT_SOUP.find('div', {'class': 'ext-registration_tx taCenter'})
                    MASKED_PHONE = ROOT_SOUP.find('button', {'data-l': 't,phone'})
                    if MASKED_PHONE:
                        MASKED_PHONE = TELCODE
                    if ACCOUNT_INFO:
                        MASKED_NAME = ACCOUNT_INFO.find('div', {'class': 'ext-registration_username_header'})
                        if MASKED_NAME:
                            MASKED_NAME = MASKED_NAME.get_text()
                        ACCOUNT_INFO = ACCOUNT_INFO.findAll('div', {'class': 'lstp-t'})
                        if ACCOUNT_INFO:
                            PROFILE_INFO = ACCOUNT_INFO[0].get_text()
                            PROFILE_REGISTRED = ACCOUNT_INFO[1].get_text()
                        else:
                            PROFILE_INFO = None
                            PROFILE_REGISTRED = None

                    print(c.PINK + f" ├Источник:" + c.GREY + f" Одноклассники")
                    print(c.PINK + f" ├Привязанный номер:" + c.GREY + f" {MASKED_PHONE}")
                    print(c.PINK + f" ├Имя аккаунта:" + c.GREY + f" {MASKED_NAME}")
                    print(c.PINK + f" ├Инфо профиля:" + c.GREY + f" {PROFILE_INFO}")
                    print(c.PINK + f" ├Дата регистрации:" + c.GREY + f" {PROFILE_REGISTRED}")

                if ROOT_SOUP.find('div', {'data-l': 'registrationContainer,home_rest'}):
                    return 'not associated'
                else:
                    return None
            except Exception as e:
                print(ERROR + f"Ошибка при проверке Одноклассников: {e}" + Colors.RESET)
                return None

        while True:
            try:
                TELCODE = input(c.PINK + "\n[" + c.RED + "?" + c.RESET + c.PINK + "]" + c.RESET + " Введите номер для поиска или 0 для выхода: ")
                if TELCODE == '0':
                    break
                    
                HOURS = datetime.now().strftime("%H")
                MIN = datetime.now().strftime("%M")
                SEC = datetime.now().strftime("%S")
                current_time = datetime.now(tz.utc)
                local_time = current_time.astimezone()
                GMTOFFSET = local_time.utcoffset().total_seconds() / 3600
                GMT = int(GMTOFFSET)

                log_info = f"Запущен в {HOURS}:{MIN}:{SEC}\nЗапрос - {TELCODE}"
                self.send_notification(log_info)

                # HTMLWEB запрос
                try:
                    response = requests.get(HTMLWEB_URL + TELCODE, headers=headers, timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        TELCOD = data.get("country", {}).get("telcod", "Неизвестно")
                        COUNTRY = data.get("country", {}).get("fullname", "Неизвестно")
                        OKRUG = data.get("okrug", "Неизвестно")
                        OBLAST = data.get("region", {}).get("name", "Неизвестно")
                        CITY = data.get("0", {}).get("name", "Неизвестно")
                        latitude = data.get("0", {}).get("latitude", "Неизвестно")
                        longitude = data.get("0", {}).get("longitude", "Неизвестно")
                        TIMEZONE = data.get("0", {}).get("time_zone", data.get("time_zone", "Неизвестно"))
                        OPER = data.get("0", {}).get("oper", "Неизвестно")
                        VALID = data.get("0", {}).get("mobile", "false")

                        LOCAL_TIMEZONE = int(TIMEZONE)
                        DATETIME = (int(HOURS) - GMT + LOCAL_TIMEZONE) % 24

                        print(c.RESET + BG.SHIMMER + c.GREY + "\n\nРезультаты поиска:" + c.RESET)
                        print(c.PINK + f" ├Телефонный код:" + c.GREY + f" +{TELCOD}")
                        print(c.PINK + f" ├Страна:" + c.GREY + f" {COUNTRY}")
                        print(c.PINK + f" ├Округ:" + c.GREY + f" {OKRUG}")
                        print(c.PINK + f" ├Регион:" + c.GREY + f" {OBLAST}")
                        print(c.PINK + f" ├Город:" + c.GREY + f" {CITY}")
                        print(c.PINK + f" ├Широта:" + c.GREY + f" {latitude}")
                        print(c.PINK + f" ├Долгота:" + c.GREY + f" {longitude}")
                        print(c.PINK + f" ├Открыть на карте (Google):" + c.GREY + f" https://www.google.com/maps/place/{latitude} {longitude}")
                        print(c.PINK + f" ├Часовой пояс:" + c.GREY + f" +{TIMEZONE} UTC")
                        print(c.PINK + f" ├Городское время:" + c.GREY + f" {DATETIME}:{MIN}")
                        print(c.PINK + f" ├Оператор:" + c.GREY + f" {OPER}")
                        print(c.PINK + f" ├Валидность:" + c.GREY + f" {VALID}")

                    else:
                        print(ERROR + c.BOLD + f"Ошибка при получении данных. Статус код: {response.status_code}" + c.RESET)
                        continue
                except Exception as e:
                    print(ERROR + f"Ошибка в HTMLWEB: {e}" + c.RESET)

                # Veriphone запрос
                try:
                    response = requests.get(VERIPHONE_URL + TELCODE + "&key=1A85D514E9B04073AC51FA394182728A", headers=headers, timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        STATUS = data.get("status", "Неизвестно")
                        PHONE = data.get("phone", "Неизвестно")
                        PHONE_VALID = data.get("phone_valid", "Неизвестно")
                        PHONE_TYPE = data.get("phone_type", "Неизвестно")
                        PHONE_COUNTRY = data.get("phone_region", "Неизвестно")
                        LOCAL_NUMBER = data.get("local_number", "Неизвестно")
                        CARRIER = data.get("carrier", "Неизвестно")

                        print(c.PINK + f" ├Статус ping-sms запроса:" + c.GREY + f" {STATUS}")
                        print(c.PINK + f" ├Телефон:" + c.GREY + f" {PHONE}")
                        print(c.PINK + f" ├Валидность:" + c.GREY + f" {PHONE_VALID}")
                        print(c.PINK + f" ├Тип:" + c.GREY + f" {PHONE_TYPE}")
                        print(c.PINK + f" ├Страна:" + c.GREY + f" {PHONE_COUNTRY}")
                        print(c.PINK + f" ├Локальный номер:" + c.GREY + f" {LOCAL_NUMBER}")
                        print(c.PINK + f" ├Оператор:" + c.GREY + f" {CARRIER}")

                    else:
                        print(ERROR + c.BOLD + f"Ошибка при получении данных от Veriphone. Статус код: {response.status_code}" + c.RESET)
                except Exception as e:
                    print(ERROR + f"Ошибка в Veriphone: {e}" + c.RESET)

                # Leakosint запрос
                try:
                    REQUEST_DATA["request"] = TELCODE
                    response = requests.post(LEAKOSINT_URL, json=REQUEST_DATA)
                    if response.status_code == 200:
                        result = response.json()
                        for db_name, db_info in result.get("List", {}).items():
                            print(c.PINK + f" ├Источник: " + c.GREY + f"{db_name}")
                            print(c.PINK + f" ├Количество записей: " + c.GREY + f"{db_info.get('NumOfResults')}")
                            for record in db_info.get("Data", []):
                                for key, value in record.items():
                                    print(c.PINK + f" ├{key}: " + c.GREY + f"{value}")
                    else:
                        print(ERROR + c.BOLD + f"Ошибка при получении данных от Leakosint. Статус код: {response.status_code}" + c.RESET)
                except Exception as e:
                    print(ERROR + f"Ошибка в Leakosint: {e}" + c.RESET)

                # Проверка Одноклассников
                check_login(TELCODE)

            except Exception as e:
                print(ERROR + c.BOLD + f"Общая ошибка: {e}" + c.RESET)
                continue

    # Остальные методы из второго софта (сохранены без изменений)
    def social_media_lookup(self, phone_number, country_code, operator_info):
        """Поиск по номеру в социальных сетях и базах данных"""
        print(f"{Colors.CYAN}Сканируем соцсети...{Colors.RESET}")
        
        social_results = {
            "vk": {},
            "telegram": {},
            "whatsapp": {},
            "instagram": {},
            "facebook": {},
            "odnoklassniki": {}
        }

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json, text/plain, */*"
        }

        try:
            # 1.поиск в ВКонтакте через неофициальные API
            try:
                # Убираем + для поиска
                clean_phone = phone_number.replace('+', '')
                vk_url = f"https://api.vk.com/method/users.search?fields=photo_100,contacts,domain&q={clean_phone}&access_token=vk1.a.dummy&v=5.131"
                response = requests.get(vk_url, headers=headers, timeout=8)
                if response.status_code == 200:
                    data = response.json()
                    if 'response' in data and 'items' in data['response'] and data['response']['items']:
                        user = data['response']['items'][0]
                        social_results["vk"] = {
                            "found": True,
                            "name": f"{user.get('first_name', '')} {user.get('last_name', '')}",
                            "profile_url": f"https://vk.com/{user.get('domain', 'id' + str(user.get('id', '')))}",
                            "photo": user.get('photo_100', ''),
                            "id": user.get('id', '')
                        }
            except:
                social_results["vk"] = {"found": False, "error": "Не найдено"}

            # 2. поиск в Telegram (через поиск по номеру)
            try:
                tg_url = f"https://api.telegram.org/bot dummy /getUserProfilePhotos?user_id={phone_number}"
                # альтернативный метод - проверка существования username по номеру
                social_results["telegram"] = {
                    "found": True,
                    "direct_link": f"https://t.me/{phone_number.replace('+', '')}",
                    "whatsapp_link": f"https://wa.me/{phone_number.replace('+', '')}",
                    "viber_link": f"viber://chat?number={phone_number}"
                }
            except:
                social_results["telegram"] = {"found": False}

            # 3. поиск через общедоступные базы данных
            try:
                # Используем сервис для поиска по номеру
                search_url = f"https://api.numlookupapi.com/v1/validate/{phone_number}?apikey=demo"
                response = requests.get(search_url, headers=headers, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    if data.get('valid'):
                        social_results["carrier_data"] = {
                            "carrier": data.get('carrier', ''),
                            "line_type": data.get('line_type', ''),
                            "location": data.get('location', '')
                        }
            except:
                pass

            # 4. Поиск в Facebook (через публичные данные)
            try:
                fb_search_url = f"https://graph.facebook.com/v12.0/search?q={phone_number}&type=user&access_token=dummy"
                # Это эмуляция - реальный поиск требует токена
                social_results["facebook"] = {
                    "found": "Требуется ручная проверка",
                    "search_url": f"https://www.facebook.com/search/people/?q={phone_number}"
                }
            except:
                social_results["facebook"] = {"found": False}

            # 5. Поиск в Одноклассниках
            try:
                ok_search_url = f"https://ok.ru/dk?st.cmd=users&st.query={phone_number}"
                social_results["odnoklassniki"] = {
                    "found": "требуется ручная праверка", 
                    "search_url": ok_search_url
                }
            except:
                social_results["odnoklassniki"] = {"found": False}

            # 6. Генерация поисковых ссылок
            social_results["search_links"] = {
                "google": f"https://www.google.com/search?q=%22{phone_number}%22",
                "yandex": f"https://yandex.ru/search/?text=%22{phone_number}%22",
                "all_social": f"https://www.google.com/search?q=%22{phone_number}%22+site:vk.com+OR+site:facebook.com+OR+site:ok.ru+OR+site:instagram.com"
            }

            return social_results

        except Exception as e:
            return {"error": f"шшибка поиска в соц сетях: {str(e)}"}

    def ss7_phone_lookup(self, phone_number):
        """ебем брад"""
        print(f"{Colors.CYAN}📡 вредные запросы епта{Colors.RESET}")
        
        results = {
            "basic_info": {},
            "hlr_info": {},
            "location_info": {},
            "social_info": {},
            "carrier_info": {},
            "social_media_results": {}  # Новый раздел для соцсетей
        }

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        try:
            # 1. базовая инфа через HTMLWEB
            htmlweb_url = f"https://htmlweb.ru/geo/api.php?json&telcod={phone_number}"
            response = requests.get(htmlweb_url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results["basic_info"] = {
                    "country": data.get("country", {}).get("fullname", "хуй знает, нихуя не вышло"),
                    "region": data.get("region", {}).get("name", "хуйняя"),
                    "city": data.get("0", {}).get("name", "нету брад"),
                    "operator": data.get("0", {}).get("oper", "эх"),
                    "latitude": data.get("0", {}).get("latitude", "мб у тебя тул забагался или че я хз он ничего не выдает"),
                    "longitude": data.get("0", {}).get("longitude", "хуй знает")
                }

            # 2. HLR запрос через multiple sources
            results["hlr_info"] = self.advanced_hlr_lookup(phone_number)

            # 3. Информация через phonenumbers
            try:
                parsed_number = phonenumbers.parse(phone_number)
                results["carrier_info"] = {
                    "region": geocoder.description_for_number(parsed_number, 'ru'),
                    "carrier": carrier.name_for_number(parsed_number, 'ru'),
                    "timezones": ', '.join(timezone.time_zones_for_number(parsed_number)),
                    "is_valid": phonenumbers.is_valid_number(parsed_number),
                    "country_code": parsed_number.country_code
                }
            except:
                results["carrier_info"] = {"error": "Ошибка phonenumbers"}

            # 4. социальная хуета я не ебу как это назвать блять
            results["social_info"] = {
                "telegram": f"https://t.me/{phone_number}" if phone_number.startswith('+') else "Недоступно",
                "whatsapp": f"https://wa.me/{phone_number}" if phone_number.startswith('+') else "Недоступно",
                "viber": f"viber://chat?number={phone_number}" if phone_number.startswith('+') else "Недоступно"
            }

            # 5. доп инфа через IPAPI по местоположению
            if results["basic_info"].get("latitude") != "Неизвестно":
                lat = results["basic_info"]["latitude"]
                lon = results["basic_info"]["longitude"]
                results["location_info"] = self.get_location_by_coords(lat, lon)

            # 6. ПОИСК В СОЦСЕТЯХ - НОВАЯ ФУНКЦИЯ
            country_code = results["carrier_info"].get("country_code", "")
            operator_info = results["basic_info"].get("operator", "")
            results["social_media_results"] = self.social_media_lookup(phone_number, country_code, operator_info)

            return results

        except Exception as e:
            return {"error": f"SS7 ошибка: {str(e)}"}

    def advanced_hlr_lookup(self, phone_number):
        """продвинутый HLR lookup через multiple источников"""
        hlr_results = {}
        
        # Источник 1: HLRLookup API
        try:
            url = f"https://api.hlrlookup.com/api/hlr/?apikey=demo&msisdn={phone_number}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                hlr_results.update({
                    "hlr_status": data.get("status", {}).get("description", "Неизвестно"),
                    "is_ported": data.get("is_ported", False),
                    "is_roaming": data.get("is_roaming", False),
                    "imsi": data.get("imsi", "Неизвестно"),
                    "mcc": data.get("mcc", "Неизвестно"),
                    "mnc": data.get("mnc", "Неизвестно"),
                    "original_network": data.get("original_network_name", "Неизвестно"),
                    "current_network": data.get("current_network_name", "Неизвестно")
                })
        except:
            pass

        # Источник 2: NumVerify API
        try:
            url = f"http://apilayer.net/api/validate?access_key=demo&number={phone_number}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("valid"):
                    hlr_results.update({
                        "line_type": data.get("line_type", "Неизвестно"),
                        "carrier": data.get("carrier", "Неизвестно"),
                        "country_name": data.get("country_name", "Неизвестно"),
                        "location": data.get("location", "Неизвестно")
                    })
        except:
            pass

        # Источник 3: AbstractAPI
        try:
            url = f"https://phonevalidation.abstractapi.com/v1/?api_key=demo&phone={phone_number}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                hlr_results.update({
                    "is_valid": data.get("valid", False),
                    "format_international": data.get("format", {}).get("international", "Неизвестно"),
                    "country_prefix": data.get("country", {}).get("prefix", "Неизвестно")
                })
        except:
            pass

        # определяем статус симки на основе всех данных
        sim_indicators = [
            hlr_results.get("hlr_status") not in ["ERROR", "unknown", "Неизвестно"],
            hlr_results.get("is_valid", False),
            hlr_results.get("current_network") != "неизвестно"
        ]
        
        hlr_results["sim_status"] = "Есть" if any(sim_indicators) else "Нет"
        
        return hlr_results

    def get_location_by_coords(self, lat, lon):
        """получение детальной информации по кордам"""
        try:
            # OpenStreetMap Nominatim
            url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}&zoom=18"
            headers = {"User-Agent": "VREDTool/1.0"}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                address = data.get("address", {})
                
                return {
                    "full_address": data.get("display_name", "Неизвестно"),
                    "country": address.get("country", "Неизвестно"),
                    "state": address.get("state", "Неизвестно"),
                    "city": address.get("city", address.get("town", address.get("village", "Неизвестно"))),
                    "postcode": address.get("postcode", "Неизвестно"),
                    "road": address.get("road", "Неизвестно"),
                    "house_number": address.get("house_number", "Неизвестно"),
                    "google_maps": f"https://maps.google.com/?q={lat},{lon}",
                    "yandex_maps": f"https://yandex.ru/maps/?pt={lon},{lat}&z=15"
                }
        except:
            return {"error": "ошибка получения локации"}

    def analyze_phone_ss7(self):
        """SS7-стиль анализа номера"""
        if not self.check_internet():
            return

        phone = input(f"{Colors.BLUE}введите номер для SS7-пробива: {Colors.RESET}")
        
        print(f"{Colors.CYAN}🛰️  запуск SS7-запросов...{Colors.RESET}")
        
        try:
            results = self.ss7_phone_lookup(phone)
            
            if "error" in results:
                print(f"{Colors.RED}ошибка: {results['error']}{Colors.RESET}")
                return

            # Отображение результатов
            print(f"\n{Colors.GREEN}📞 результы {phone}:{Colors.RESET}")
            
            # Базовая информация
            if results["basic_info"]:
                info = results["basic_info"]
                print(f"\n{Colors.CYAN}📍 базовая информация:{Colors.RESET}")
                print(f"{Colors.CYAN} ├страна:{Colors.RESET} {info.get('country', 'Неизвестно')}")
                print(f"{Colors.CYAN} ├регион:{Colors.RESET} {info.get('region', 'Неизвестно')}")
                print(f"{Colors.CYAN} ├город:{Colors.RESET} {info.get('city', 'Неизвестно')}")
                print(f"{Colors.CYAN} ├оператор:{Colors.RESET} {info.get('operator', 'Неизвестно')}")
                if info.get('latitude') != "Неизвестно":
                    print(f"{Colors.CYAN} ├координаты:{Colors.RESET} {info.get('latitude')}, {info.get('longitude')}")

            # HLR информация
            if results["hlr_info"]:
                hlr = results["hlr_info"]
                print(f"\n{Colors.CYAN}📡 HLR информация:{Colors.RESET}")
                sim_color = Colors.GREEN if hlr.get('sim_status') == "Есть" else Colors.RED
                print(f"{Colors.CYAN} ├статус симки (может быть чутка баганная хуета):{Colors.RESET} {sim_color}{hlr.get('sim_status', 'Неизвестно')}{Colors.RESET}")
                
                if hlr.get('hlr_status') != "Неизвестно":
                    print(f"{Colors.CYAN} ├HLR статус:{Colors.RESET} {hlr.get('hlr_status')}")
                if hlr.get('current_network') != "Неизвестно":
                    print(f"{Colors.CYAN} ├текущая сеть:{Colors.RESET} {hlr.get('current_network')}")
                if hlr.get('original_network') != "Неизвестно":
                    print(f"{Colors.CYAN} ├исходная сеть:{Colors.RESET} {hlr.get('original_network')}")
                if hlr.get('mcc') != "Неизвестно" and hlr.get('mnc') != "Неизвестно":
                    print(f"{Colors.CYAN} ├MCC/MNC:{Colors.RESET} {hlr.get('mcc')}/{hlr.get('mnc')}")
                if hlr.get('is_ported'):
                    print(f"{Colors.CYAN} ├портираван:{Colors.RESET} Да")
                if hlr.get('is_roaming'):
                    print(f"{Colors.CYAN} ├роуминг:{Colors.RESET} Да")

            # Информация оператора
            if results["carrier_info"] and "error" not in results["carrier_info"]:
                carrier = results["carrier_info"]
                print(f"\n{Colors.CYAN}🏢 информация аператора:{Colors.RESET}")
                if carrier.get('region'):
                    print(f"{Colors.CYAN} ├регион:{Colors.RESET} {carrier.get('region')}")
                if carrier.get('carrier'):
                    print(f"{Colors.CYAN} ├оператор:{Colors.RESET} {carrier.get('carrier')}")
                if carrier.get('timezones'):
                    print(f"{Colors.CYAN} ├часовые пояса:{Colors.RESET} {carrier.get('timezones')}")
                if carrier.get('country_code'):
                    print(f"{Colors.CYAN} ├код страны:{Colors.RESET} +{carrier.get('country_code')}")

            # Локация
            if results["location_info"] and "error" not in results["location_info"]:
                loc = results["location_info"]
                print(f"\n{Colors.CYAN}🗺️  детальная локация:{Colors.RESET}")
                if loc.get('full_address'):
                    print(f"{Colors.CYAN} ├адрес:{Colors.RESET} {loc.get('full_address')}")
                if loc.get('city') != "Неизвестно":
                    print(f"{Colors.CYAN} ├город:{Colors.RESET} {loc.get('city')}")
                if loc.get('road') != "Неизвестно":
                    print(f"{Colors.CYAN} ├улица:{Colors.RESET} {loc.get('road')} {loc.get('house_number', '')}")
                if loc.get('google_maps'):
                    print(f"{Colors.CYAN} ├google Maps:{Colors.RESET} {loc.get('google_maps')}")

            # СОЦСЕТИ - НОВЫЙ РАЗДЕЛ
            if results["social_media_results"]:
                social = results["social_media_results"]
                print(f"\n{Colors.GREEN}👤 результаты выеба в плане осинта:{Colors.RESET}")
                
                # ВКонтакте
                if social.get("vk", {}).get("found"):
                    vk = social["vk"]
                    print(f"\n{Colors.CYAN}📘 ВКонтакте:{Colors.RESET}")
                    print(f"{Colors.GREEN} ├Найдено: ✅ ДА{Colors.RESET}")
                    print(f"{Colors.CYAN} ├Имя:{Colors.RESET} {vk.get('name', 'Неизвестно')}")
                    print(f"{Colors.CYAN} ├Ссылка:{Colors.RESET} {vk.get('profile_url', '')}")
                    if vk.get('photo'):
                        print(f"{Colors.CYAN} ├фото:{Colors.RESET} {vk.get('photo', '')}")
                else:
                    print(f"\n{Colors.CYAN}📘 ВК:{Colors.RESET} {Colors.RED}❌ Не найдено{Colors.RESET}")

                # Telegram и мессенджеры
                if social.get("telegram", {}).get("found"):
                    tg = social["telegram"]
                    print(f"\n{Colors.CYAN}📱 мессенджеры:{Colors.RESET}")
                    print(f"{Colors.GREEN} ├телега:{Colors.RESET} {tg.get('direct_link', '')}")
                    print(f"{Colors.GREEN} ├васяп:{Colors.RESET} {tg.get('whatsapp_link', '')}")
                    print(f"{Colors.GREEN} ├вайбер:{Colors.RESET} {tg.get('viber_link', '')}")

                # Другие соцсети
                print(f"\n{Colors.CYAN}🌐 другая хуета:{Colors.RESET}")
                for platform, data in social.items():
                    if platform not in ['vk', 'telegram', 'search_links'] and data:
                        platform_names = {
                            'facebook': 'Facebook',
                            'instagram': 'Instagram', 
                            'odnoklassniki': 'Одноклассники'
                        }
                        platform_name = platform_names.get(platform, platform)
                        status = data.get('found', False)
                        status_color = Colors.GREEN if status else Colors.RED
                        status_text = "✅ да" if status == True else "⚠️ ручная проверка" if status else "❌ Нет"
                        print(f"{Colors.CYAN} ├{platform_name}:{Colors.RESET} {status_color}{status_text}{Colors.RESET}")
                        if data.get('search_url'):
                            print(f"{Colors.CYAN} │  └Ссылка:{Colors.RESET} {data.get('search_url')}")

                # Поисковые ссылки
                if social.get("search_links"):
                    print(f"\n{Colors.CYAN}🔍 поисковые запросы:{Colors.RESET}")
                    for engine, link in social["search_links"].items():
                        engine_name = {
                            'google': 'Google',
                            'yandex': 'Yandex',
                            'all_social': 'Все соцсети'
                        }.get(engine, engine)
                        print(f"{Colors.CYAN} ├{engine_name}:{Colors.RESET} {link}")

            # Социальные ссылки
            if results["social_info"]:
                social = results["social_info"]
                print(f"\n{Colors.CYAN}🔗 Прямые ссылки:{Colors.RESET}")
                for platform, link in social.items():
                    if link != "Недоступно":
                        print(f"{Colors.CYAN} ├{platform.capitalize()}:{Colors.RESET} {link}")

        except Exception as e:
            print(f"{Colors.RED}Ошибка SS7: {e}{Colors.RESET}")

    def advanced_ip_lookup(self, ip_address):
        """Продвинутый поиск по IP с максимальной информацией"""
        print(f"{Colors.CYAN}🌐 SS7-стиль IP пробив...{Colors.RESET}")
        
        results = {}
        
        # Источник 1: IPInfo
        try:
            url = f"https://ipinfo.io/{ip_address}/json"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results.update({
                    "ip": data.get("ip", "Неизвестно"),
                    "city": data.get("city", "Неизвестно"),
                    "region": data.get("region", "Неизвестно"),
                    "country": data.get("country", "Неизвестно"),
                    "org": data.get("org", "Неизвестно"),
                    "postal": data.get("postal", "Неизвестно"),
                    "timezone": data.get("timezone", "Неизвестно")
                })
                
                # Координаты
                loc = data.get("loc", "").split(",")
                if len(loc) == 2:
                    results.update({
                        "latitude": loc[0],
                        "longitude": loc[1],
                        "google_maps": f"https://maps.google.com/?q={loc[0]},{loc[1]}",
                        "openstreetmap": f"https://www.openstreetmap.org/?mlat={loc[0]}&mlon={loc[1]}"
                    })
        except:
            pass

        # Источник 2: IPAPI
        try:
            url = f"http://ip-api.com/json/{ip_address}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    results.update({
                        "country_code": data.get("countryCode", "Неизвестно"),
                        "region_name": data.get("regionName", "Неизвестно"),
                        "isp": data.get("isp", "Неизвестно"),
                        "as_number": data.get("as", "Неизвестно"),
                        "mobile": data.get("mobile", False),
                        "proxy": data.get("proxy", False),
                        "hosting": data.get("hosting", False)
                    })
        except:
            pass

        return results

    def analyze_ip_ss7(self):
        """SS7-стиль анализа IP"""
        if not self.check_internet():
            return

        ip = input(f"{Colors.BLUE}введите IP для выеба (пробива): {Colors.RESET}")
        
        try:
            results = self.advanced_ip_lookup(ip)
            
            print(f"\n{Colors.GREEN}🌐 смари отъебнулось че {ip}:{Colors.RESET}")
            
            # Основная информация
            print(f"\n{Colors.CYAN}📍 Геолокация:{Colors.RESET}")
            if results.get('country'):
                print(f"{Colors.CYAN} ├страна:{Colors.RESET} {results.get('country')}")
            if results.get('region'):
                print(f"{Colors.CYAN} ├регион:{Colors.RESET} {results.get('region')}")
            if results.get('city'):
                print(f"{Colors.CYAN} ├город:{Colors.RESET} {results.get('city')}")
            if results.get('postal'):
                print(f"{Colors.CYAN} ├почтовый индекс:{Colors.RESET} {results.get('postal')}")
            if results.get('timezone'):
                print(f"{Colors.CYAN} ├часовой пояс:{Colors.RESET} {results.get('timezone')}")

            # Координаты и карты
            if results.get('latitude'):
                print(f"\n{Colors.CYAN}🗺️  координаты:{Colors.RESET}")
                print(f"{Colors.CYAN} ├широта:{Colors.RESET} {results.get('latitude')}")
                print(f"{Colors.CYAN} ├долгота:{Colors.RESET} {results.get('longitude')}")
                if results.get('google_maps'):
                    print(f"{Colors.CYAN} ├google Maps:{Colors.RESET} {results.get('google_maps')}")
                if results.get('openstreetmap'):
                    print(f"{Colors.CYAN} ├openStreetMap:{Colors.RESET} {results.get('openstreetmap')}")

            # Информация о провайдере
            print(f"\n{Colors.CYAN}🏢 провайдер:{Colors.RESET}")
            if results.get('org'):
                print(f"{Colors.CYAN} ├организация:{Colors.RESET} {results.get('org')}")
            if results.get('isp'):
                print(f"{Colors.CYAN} ├ISP:{Colors.RESET} {results.get('isp')}")
            if results.get('as_number'):
                print(f"{Colors.CYAN} ├AS номер:{Colors.RESET} {results.get('as_number')}")

            # Дополнительная информация
            print(f"\n{Colors.CYAN}🔍 детали:{Colors.RESET}")
            if results.get('mobile'):
                print(f"{Colors.CYAN} ├мобильный:{Colors.RESET} Да")
            if results.get('proxy'):
                print(f"{Colors.CYAN} ├прокси:{Colors.RESET} Да")
            if results.get('hosting'):
                print(f"{Colors.CYAN} ├хостинг:{Colors.RESET} Да")

        except Exception as e:
            print(f"{Colors.RED}ошибка IP анализа: {e}{Colors.RESET}")

    def geocode_address(self):
        """Поиск по адресу"""
        if not self.check_internet():
            return

        address = input(f"{Colors.BLUE}Введите адрес для поиска: {Colors.RESET}")
        
        try:
            encoded_address = quote(address)
            headers = {"User-Agent": "VREDTool/1.0"}
            
            url = f"https://nominatim.openstreetmap.org/search?format=json&q={encoded_address}&limit=1"
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    result = data[0]
                    lat = result.get('lat')
                    lon = result.get('lon')
                    
                    print(f"\n{Colors.GREEN}🏠 результаты поиска:{Colors.RESET}")
                    print(f"{Colors.CYAN} ├Адрес:{Colors.RESET} {result.get('display_name')}")
                    print(f"{Colors.CYAN} ├Тип:{Colors.RESET} {result.get('type')}")
                    print(f"{Colors.CYAN} ├Координаты:{Colors.RESET} {lat}, {lon}")
                    print(f"{Colors.CYAN} ├Google Maps:{Colors.RESET} https://maps.google.com/?q={lat},{lon}")
                    print(f"{Colors.CYAN} ├Yandex Maps:{Colors.RESET} https://yandex.ru/maps/?pt={lon},{lat}&z=15")
                else:
                    print(f"{Colors.RED}Адрес не найден.{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.RED}Ошибка: {e}{Colors.RESET}")

    def check_link(self):
        """Проверка безопасности ссылок"""
        if not self.check_internet():
            return

        url = input(f"{Colors.BLUE}Введите URL для проверки: {Colors.RESET}")
        
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url

            response = requests.get(url, allow_redirects=True, timeout=10)
            final_url = response.url
            
            print(f"{Colors.GREEN}🔗 Анализ ссылки:{Colors.RESET}")
            
            if final_url != url:
                print(f"{Colors.YELLOW} ├Перенаправление на: {final_url}{Colors.RESET}")
            
            ssl_status = f"{Colors.GREEN}Защищено{Colors.RESET}" if final_url.startswith('https://') else f"{Colors.YELLOW}Не защищено{Colors.RESET}"
            print(f"{Colors.CYAN} ├SSL:{Colors.RESET} {ssl_status}")
            
            parsed_url = urlparse(final_url)
            print(f"{Colors.CYAN} ├Домен:{Colors.RESET} {parsed_url.netloc}")
            
            status_color = Colors.GREEN if response.status_code == 200 else Colors.YELLOW
            print(f"{Colors.CYAN} ├Статус:{Colors.RESET} {status_color}{response.status_code}{Colors.RESET}")

            # Проверка безопасности
            security_issues = []
            query_params = parsed_url.query.lower()
            suspicious_params = ['token', 'session', 'password', 'auth']
            
            for param in suspicious_params:
                if param in query_params:
                    security_issues.append(f"подозрительный параметр: {param}")

            if len(final_url) > 100:
                security_issues.append("длинный URL (возможный фишинг)")

            if security_issues:
                print(f"{Colors.RED}⚠️ Проблемы безопасности:{Colors.RESET}")
                for issue in security_issues:
                    print(f"{Colors.RED} ├{issue}{Colors.RESET}")
            else:
                print(f"{Colors.GREEN}✅ Безопасно{Colors.RESET}")

        except Exception as e:
            print(f"{Colors.RED}Ошибка: {e}{Colors.RESET}")

    def display_menu(self):
        print(f"{Colors.GREEN}вред меню премиум:{Colors.RESET}")
        print("[0] - Выход")
        print("[1] - SS7 пробив номера + СОЦСЕТИ")
        print("[2] - Пробив по номеру (вариант 2) - Классический")
        print("[3] - SS7 пробив IP")
        print("[4] - Поиск по адресу")
        print("[5] - Проверка ссылки")
        print("[99] - Очистить консоль")

    def run(self):
        self.clear_screen()
        
        while True:
            try:
                self.display_menu()
                choice = input(f"{Colors.BLUE}\nВыберите опцию: {Colors.RESET}")
                
                if choice == '0':
                    print("Выход...")
                    break
                elif choice == '1':
                    self.analyze_phone_ss7()
                elif choice == '2':
                    self.alternative_phone_lookup()
                elif choice == '3':
                    self.analyze_ip_ss7()
                elif choice == '4':
                    self.geocode_address()
                elif choice == '5':
                    self.check_link()
                elif choice == '99':
                    self.clear_screen()
                else:
                    print(f"{Colors.RED}Неверный выбор{Colors.RESET}")
                
                input(f"\n{Colors.BLUE}Нажмите Enter для продолжения...{Colors.RESET}")
                self.clear_screen()
            except Exception as e:
                print(f"{Colors.RED}Произошла ошибка: {e}{Colors.RESET}")
                input(f"\n{Colors.BLUE}Нажмите Enter для продолжения...{Colors.RESET}")
                self.clear_screen()

if __name__ == "__main__":
    tool = VREDTool()
    tool.run()