from django.core.cache import cache  # Імпортуємо кеш
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import BrawlStatsSerializer
from rest_framework import status, generics
from requests.exceptions import RequestException, Timeout
from django.contrib.auth import authenticate
from .models import User

#User.objects.filter(id=user.id)

# class UserRegister(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserRegisterSerializers

#Brawl Stars Site
class UserBrawl(APIView):
    def get(self, request, tag):
        # 1. Створюємо унікальний ключ для кешу (наприклад: player_PR82PLQPQ)
        cache_key = f"player_stats_{tag}"
        cached_response = cache.get(cache_key)

        if cached_response:
            return Response(cached_response, status=200)

        TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiIsImtpZCI6IjI4YTMxOGY3LTAwMDAtYTFlYi03ZmExLTJjNzQzM2M2Y2NhNSJ9.eyJpc3MiOiJzdXBlcmNlbGwiLCJhdWQiOiJzdXBlcmNlbGw6Z2FtZWFwaSIsImp0aSI6ImM2MzM2NjBkLWM4ZmUtNDE2ZS1hMGJhLTJiNjA5NjY3YjVmYSIsImlhdCI6MTc4MDU5ODEzMiwic3ViIjoiZGV2ZWxvcGVyLzUxOWJmZWNmLTI0ZjYtOWMyNi1kY2NiLThlODk5YzBlZWViMCIsInNjb3BlcyI6WyJicmF3bHN0YXJzIl0sImxpbWl0cyI6W3sidGllciI6ImRldmVsb3Blci9zaWx2ZXIiLCJ0eXBlIjoidGhyb3R0bGluZyJ9LHsiY2lkcnMiOlsiMTc2LjEyMS4xMy4yNDIiXSwidHlwZSI6ImNsaWVudCJ9XX0.I70xLKv_TJ-ZYN9sc_Pl_5PnQ7kc8lc2nUl1EE5awAWoHV36kCtCx-U1sNueXMIs2UiDpbhm1Q-Bmfc171eVhQ"
        URL = f"https://api.brawlstars.com/v1/players/%23{tag}"
        headers = {"Authorization": f"Bearer {TOKEN}"}

        try:
            # ДОДАНО timeout=5: чекаємо відповідь не довше 5 секунд
            response = requests.get(URL, headers=headers, timeout=5)

            if response.status_code == 200:
                raw_data = response.json()
                club_tag = raw_data.get("club", {}).get("tag")
                
                # Ініціалізуємо club_info порожнім, щоб серіалізатор не видав помилку
                raw_data['club_info'] = {}

                if club_tag:
                    clean_club_tag = club_tag.replace("#", "%23")
                    club_url = f"https://api.brawlstars.com/v1/clubs/{clean_club_tag}"
                    try:
                        # ДОДАНО timeout=3 для запиту клубу
                        club_response = requests.get(club_url, headers=headers, timeout=3)
                        if club_response.status_code == 200:
                            raw_data['club_info'] = club_response.json()
                    except (RequestException, Timeout):
                        pass # Якщо клуб не відповів, просто йдемо далі з порожнім club_info

                serializer = BrawlStatsSerializer(raw_data)
                cache.set(cache_key, serializer.data, timeout=300) 
                return Response(serializer.data, status=200)

            return Response(
                {"error": "Player not found"}, 
                status=response.status_code if response.status_code >= 400 else 400
            )

        # ФІКС: якщо API лежить або таймаут — повертаємо помилку замість падіння сервера
        except (RequestException, Timeout):
            return Response(
                {"error": "Brawl Stars API is not responding. Try again later."}, 
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )